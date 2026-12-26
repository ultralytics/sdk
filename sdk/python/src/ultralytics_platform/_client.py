# Ultralytics 🚀 AGPL-3.0 License - https://ultralytics.com/license

from __future__ import annotations

import json
import os
import time
from collections.abc import Iterator, Sequence
from concurrent.futures import ThreadPoolExecutor
from contextvars import copy_context
from functools import partial
from io import TextIOBase
from pathlib import Path
from typing import Any
from urllib.parse import quote, urljoin

import requests
from requests.adapters import HTTPAdapter
from requests.structures import CaseInsensitiveDict
from urllib3.fields import RequestField

from ._auth import get_api_key
from ._exceptions import APIConnectionError, APIError
from ._hooks import response_hook


def _resolve_api_key(api_key: str | None) -> str | None:
    """Resolve explicit credentials, the environment, then the optional provider."""
    if api_key is not None:
        return api_key
    if api_key := os.environ.get("ULTRALYTICS_API_KEY"):
        return api_key
    return get_api_key()


class NotGiven:
    """Sentinel for omitted request values."""

    def __bool__(self) -> bool:
        return False

    def __repr__(self) -> str:
        return "NOT_GIVEN"


NOT_GIVEN = NotGiven()
MAX_CONNECTIONS = 100


def _path_parameter(value: Any, *, explode: bool, allow_reserved: bool) -> str:
    safe = ":/?#[]@!$&'()*+,;=" if allow_reserved else ""

    def encode(item: Any) -> str:
        return quote(str(item), safe=safe)

    if isinstance(value, dict):
        parts = (
            [f"{encode(key)}={encode(item)}" for key, item in value.items()]
            if explode
            else [encode(item) for pair in value.items() for item in pair]
        )
        return ",".join(parts)
    if isinstance(value, Sequence) and not isinstance(value, (str, bytes)):
        return ",".join(encode(item) for item in value)
    return encode(value)


def _wire_value(value: Any) -> str:
    return "" if value is None else str(value).lower() if isinstance(value, bool) else str(value)


def _query_parameter(name: str, value: Any, *, style: str, explode: bool) -> list[tuple[str, str]]:
    if value is None or isinstance(value, NotGiven):
        return []
    if isinstance(value, dict):
        if style == "deepObject":
            return [(f"{name}[{key}]", _wire_value(item)) for key, item in value.items()]
        if explode:
            return [(key, _wire_value(item)) for key, item in value.items()]
        return [(name, ",".join(str(item) for pair in value.items() for item in pair))]
    if isinstance(value, Sequence) and not isinstance(value, (str, bytes)):
        if style == "form" and explode:
            return [(name, _wire_value(item)) for item in value]
        separator = " " if style == "spaceDelimited" else "|" if style == "pipeDelimited" else ","
        return [(name, separator.join(str(item) for item in value))]
    return [(name, _wire_value(value))]


def _without_none(values: dict[str, Any]) -> dict[str, Any]:
    return {key: value for key, value in values.items() if value is not None and not isinstance(value, NotGiven)}


def _without_not_given(values: Any) -> Any:
    if isinstance(values, dict):
        return {key: value for key, value in values.items() if not isinstance(value, NotGiven)}
    return None if isinstance(values, NotGiven) else values


def _json_value(value: Any) -> Any:
    """Drop omitted values and turn any sequence into a list so the payload is JSON serializable."""
    if isinstance(value, dict):
        return {key: _json_value(item) for key, item in value.items() if not isinstance(item, NotGiven)}
    if isinstance(value, Sequence) and not isinstance(value, (str, bytes)):
        return [_json_value(item) for item in value]
    return None if isinstance(value, NotGiven) else value


def _form_data(values: dict[str, Any], *, multipart: bool) -> list[tuple[str, str]]:
    """Encode object fields as JSON parts for multipart bodies and as exploded fields for URL-encoded bodies."""
    fields: dict[str, Any] = {}
    for name, value in _without_not_given(values).items():
        if isinstance(value, dict) and not multipart:
            fields.update(value)
        else:
            fields[name] = value
    return [
        (name, json.dumps(item) if isinstance(item, dict) else _wire_value(item))
        for name, value in fields.items()
        for item in (value if isinstance(value, (list, tuple)) else [value])
    ]


class _Multipart:
    """Multipart body that streams its files, which requests would load into memory."""

    def __init__(self, data: list[tuple[str, str]], files: dict[str, Any]) -> None:
        boundary = os.urandom(16).hex()
        self.content_type = f"multipart/form-data; boundary={boundary}"
        self._parts: list[Any] = []
        named = {
            name: file if isinstance(file, tuple) else (Path(str(getattr(file, "name", "upload"))).name, file)
            for name, file in files.items()
        }
        for name, value in [*data, *named.items()]:
            field = RequestField.from_tuples(name, value)
            content = field.data.encode() if isinstance(field.data, str) else field.data
            if isinstance(content, TextIOBase):
                raise TypeError("Multipart file uploads must be opened in binary mode, not text mode.")
            self._parts += [f"--{boundary}\r\n{field.render_headers()}".encode(), content, b"\r\n"]
        self._parts.append(f"--{boundary}--\r\n".encode())
        known = all(isinstance(part, bytes) or part.seekable() for part in self._parts)
        # requests reads len for Content-Length and sends chunks when it is 0
        self.len = known and sum(
            len(part) if isinstance(part, bytes) else part.seek(0, os.SEEK_END) for part in self._parts
        )

    def __iter__(self) -> Iterator[bytes]:
        for part in self._parts:
            if isinstance(part, bytes):
                yield part
                continue
            if part.seekable():
                part.seek(0)
            while chunk := part.read(65536):
                yield chunk


def _parse_response(response: requests.Response, *, text: bool) -> Any:
    """Return the decoded body of a successful response or raise APIError."""
    if "charset" not in response.headers.get("content-type", "").lower():
        response.encoding = "utf-8"  # requests guesses the encoding, or uses ISO-8859-1 for text
    if not response.ok:
        raise APIError(response.status_code, response.text, response.headers.get("x-request-id"))
    if response.status_code == 204 or not response.content:
        return None
    media_type = response.headers.get("content-type", "").split(";", 1)[0].strip().lower()
    if media_type == "application/json" or media_type.endswith("+json"):
        return json.loads(response.content)
    if text or media_type.startswith("text/"):
        return response.text
    return response.content


def _retry_delay(response: requests.Response | None, attempt: int) -> float:
    if response is not None:
        try:
            return min(max(float(response.headers.get("retry-after", "")), 0.0), 60.0)
        except ValueError:
            pass
    return min(0.5 * 2.0**attempt, 8.0)


class SyncAPIClient:
    def __init__(
        self,
        *,
        api_key: str | None,
        base_url: str,
        timeout: float | tuple[float, float],
        max_retries: int,
        retry_methods: Sequence[str],
        http_client: requests.Session | None,
    ) -> None:
        self._client = http_client or requests.Session()
        if http_client is None:
            for scheme in ("http://", "https://"):
                self._client.mount(scheme, HTTPAdapter(pool_maxsize=MAX_CONNECTIONS))
            self._client.hooks["response"].append(response_hook)
        self._base_url = f"{base_url.rstrip('/')}/"
        self._api_key = api_key
        self._timeout = timeout
        self._max_retries = max_retries
        self._retry_methods = {method.upper() for method in retry_methods}

    def _request_kwargs(self, path: str, kwargs: dict[str, Any]) -> dict[str, Any]:
        """Encode one operation's inputs as requests.Session.request arguments."""
        headers = CaseInsensitiveDict(_without_none(kwargs.get("headers") or {}))
        headers.update(kwargs.get("extra_headers") or {})
        if self._api_key and (auth := kwargs.get("auth")):
            headers.setdefault(auth[0], f"{auth[1]}{self._api_key}")
        server = kwargs.get("server")
        data = _without_not_given(kwargs.get("content"))
        if isinstance(data, str):
            data = data.encode()
        elif files := _without_not_given(kwargs.get("files")):
            data = _Multipart(kwargs.get("data") or [], files)
            headers.setdefault("Content-Type", data.content_type)
        elif (body := _json_value(kwargs.get("json"))) is not None:
            data = json.dumps(body, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode()
            headers.setdefault("Content-Type", "application/json")
        return {
            "url": urljoin(self._base_url, f"{server.rstrip('/')}/{path.lstrip('/')}" if server else path.lstrip("/")),
            "params": kwargs.get("params"),
            "headers": headers,
            "cookies": _without_none(kwargs.get("cookies") or {}),
            "data": kwargs.get("data") if data is None else data,
            "timeout": self._timeout if kwargs.get("timeout") is None else kwargs["timeout"],
            "allow_redirects": False,
            "auth": self._client.auth or (lambda request: request),  # .netrc must not replace the Authorization header
        }

    def request(self, method: str, path: str, **kwargs: Any) -> Any:
        retryable = method.upper() in self._retry_methods
        request_kwargs = self._request_kwargs(path, kwargs)
        for attempt in range(self._max_retries + 1):
            try:
                response = self._client.request(method, **request_kwargs)
            except requests.RequestException as error:
                if not retryable or attempt == self._max_retries:
                    raise APIConnectionError(str(error) or type(error).__name__) from error
                time.sleep(_retry_delay(None, attempt))
                continue
            if (
                (retryable or (response.status_code == 429 and kwargs.get("json") is not None))
                and attempt < self._max_retries
                and (response.status_code in {408, 409, 429} or response.status_code >= 500)
            ):
                time.sleep(_retry_delay(response, attempt))
                continue
            return _parse_response(response, text=kwargs.get("text", False))
        raise APIConnectionError("Request was not attempted")

    def close(self) -> None:
        self._client.close()


class AsyncAPIClient(SyncAPIClient):
    """Run each HTTP attempt of the synchronous client in a worker thread."""

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        # asyncio.to_thread would allow only CPU count + 4 calls at once and delay the exit of asyncio.run
        self._executor = ThreadPoolExecutor(MAX_CONNECTIONS)

    async def request(self, method: str, path: str, **kwargs: Any) -> Any:
        import asyncio

        loop = asyncio.get_running_loop()
        retryable = method.upper() in self._retry_methods
        request_kwargs = self._request_kwargs(path, kwargs)
        for attempt in range(self._max_retries + 1):
            try:
                response = await loop.run_in_executor(
                    self._executor, partial(copy_context().run, self._client.request, method, **request_kwargs)
                )
            except requests.RequestException as error:
                if not retryable or attempt == self._max_retries:
                    raise APIConnectionError(str(error) or type(error).__name__) from error
                await asyncio.sleep(_retry_delay(None, attempt))
                continue
            if (
                (retryable or (response.status_code == 429 and kwargs.get("json") is not None))
                and attempt < self._max_retries
                and (response.status_code in {408, 409, 429} or response.status_code >= 500)
            ):
                await asyncio.sleep(_retry_delay(response, attempt))
                continue
            return _parse_response(response, text=kwargs.get("text", False))
        raise APIConnectionError("Request was not attempted")

    async def close(self) -> None:
        self._executor.shutdown(wait=False, cancel_futures=True)
        self._client.close()
