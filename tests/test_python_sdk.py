# Ultralytics 🚀 AGPL-3.0 License - https://ultralytics.com/license

from __future__ import annotations

import asyncio
import inspect
import json
import re
from io import BytesIO
from pathlib import Path
from threading import Barrier
from typing import Any, BinaryIO, Literal, get_args, get_origin, get_type_hints

import pytest
import requests
from test_cli import API, loopback
from ultralytics_platform import APIError, AsyncPlatform, Platform

DOCUMENT = json.loads((Path(__file__).parents[1] / "openapi.json").read_text())
HTTP_METHODS = {"delete", "get", "patch", "post", "put"}


def required_arguments(method: Any) -> dict[str, Any]:
    result: dict[str, Any] = {}
    hints = get_type_hints(method)
    for parameter in inspect.signature(method).parameters.values():
        if parameter.default is not inspect.Parameter.empty:
            continue
        annotation = hints[parameter.name]
        origin = get_origin(annotation)
        if origin is Literal:
            result[parameter.name] = get_args(annotation)[0]
        elif annotation is BinaryIO:
            result[parameter.name] = BytesIO(b"test")
        elif origin is list:
            result[parameter.name] = []
        elif origin is dict:
            result[parameter.name] = {}
        elif annotation is bool:
            result[parameter.name] = True
        elif annotation in {float, int}:
            result[parameter.name] = 1
        else:
            result[parameter.name] = "test"
    return result


def operations(client: Platform | AsyncPlatform) -> list[Any]:
    return [
        method
        for name, resource in vars(client).items()
        if not name.startswith("_")
        for method_name, method in inspect.getmembers(resource, inspect.ismethod)
        if not method_name.startswith("_")
    ]


def expected_requests() -> list[tuple[str, str]]:
    return sorted(
        (method.upper(), re.sub(r"\{[^}]+\}", "test", path))
        for path, path_item in DOCUMENT["paths"].items()
        for method in path_item
        if method in HTTP_METHODS
    )


def test_priority_resource_requests() -> None:
    received = []

    def reply(handler, body):
        received.append((handler.command, handler.path, handler.headers["Authorization"], body))
        return 200, {"ok": True}

    # A custom session skips the response hook, which would wake a real On Premise worker
    with loopback(reply) as url, Platform(api_key="ul_test", base_url=url, http_client=requests.Session()) as client:
        datasets = client.datasets.list("user", limit=2)
        client.models.retrieve("user", "project", "model")
        client.deployments.create(
            "user", project="project", model="model", deployment="production", name="Production", region="us-central1"
        )
        client.training.start(model_id="model-id", train_args={"epochs": 10})
        client.exports.create("user", "project", "model", format="onnx")

    assert [request[:2] for request in received] == [
        ("GET", f"{API}/datasets/user?limit=2"),
        ("GET", f"{API}/models/user/project/model"),
        ("POST", f"{API}/deployments/user"),
        ("POST", f"{API}/training/start"),
        ("POST", f"{API}/models/user/project/model/exports"),
    ]
    assert datasets == {"ok": True}
    assert all(request[2] == "Bearer ul_test" for request in received)
    assert (
        received[2][3]
        == b'{"project":"project","model":"model","deployment":"production","name":"Production","region":"us-central1"}'
    )


def test_async_calls_run_in_parallel() -> None:
    barrier = Barrier(10)  # answers only when all calls are in flight; asyncio.to_thread allows 8 on a 4-CPU runner

    def reply(handler, body):
        barrier.wait(timeout=10)
        return 200, {"path": handler.path}

    async def run(url: str) -> list[Any]:
        async with AsyncPlatform(api_key="ul_test", base_url=url, max_retries=0) as client:
            return await asyncio.gather(*(client.datasets.list("user", limit=n) for n in range(10)))

    with loopback(reply) as url:
        assert asyncio.run(run(url)) == [{"path": f"{API}/datasets/user?limit={n}"} for n in range(10)]


def test_all_operations_serialize() -> None:
    received = []

    def reply(handler, body):
        received.append((handler.command, handler.path.split("?")[0]))
        return 200, {"ok": True}

    with loopback(reply) as url:
        options = {"api_key": "ul_test", "base_url": url}
        with Platform(**options, http_client=requests.Session()) as client:
            for method in operations(client):
                method(**required_arguments(method))
        assert sorted(received) == expected_requests()
        received.clear()

        async def run() -> None:
            async with AsyncPlatform(**options, http_client=requests.Session()) as client:
                for method in operations(client):
                    await method(**required_arguments(method))

        asyncio.run(run())
        assert sorted(received) == expected_requests()


def test_api_error_details() -> None:
    with (
        loopback(lambda *_: (422, {"detail": "invalid"}, {"x-request-id": "request-1"})) as url,
        Platform(api_key="ul_test", base_url=url) as client,
        pytest.raises(APIError) as raised,
    ):
        client.datasets.list("user")

    assert raised.value.status_code == 422
    assert raised.value.body == '{"detail": "invalid"}'
    assert raised.value.request_id == "request-1"


def test_retries_and_response_bodies() -> None:
    replies = iter(
        [
            (503, b"", {"retry-after": "0"}),
            (200, "plain é".encode(), {"content-type": "text/plain"}),
            (200, b"\x00bytes", {"content-type": "application/octet-stream"}),
            (204, b""),
            (503, b""),
        ]
    )
    with (
        loopback(lambda *_: next(replies)) as url,
        Platform(api_key="ul_test", base_url=url, max_retries=1, http_client=requests.Session()) as client,
    ):
        assert client.datasets.list("user") == "plain é"  # GET retried the 503
        assert client.datasets.list("user") == b"\x00bytes"
        assert client.datasets.list("user") is None
        with pytest.raises(APIError) as raised:
            client.training.start(model_id="m", train_args={})  # POST is never repeated after a 503
    assert raised.value.status_code == 503 and next(replies, None) is None
