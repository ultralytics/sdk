# Ultralytics 🚀 AGPL-3.0 License - https://ultralytics.com/license

from __future__ import annotations

from collections.abc import Sequence

import requests

from ._client import SyncAPIClient, _resolve_api_key
from .resources import (
    Account,
    Agents,
    Billing,
    Datasets,
    Deployments,
    Explore,
    Exports,
    Images,
    Inference,
    Lifecycle,
    Models,
    Projects,
    StorageIntegrations,
    Training,
    Upload,
)


class Platform:
    """Client for the Ultralytics Platform API."""

    def __init__(
        self,
        *,
        api_key: str | None = None,
        base_url: str = "https://api.ultralytics.com",
        timeout: float | tuple[float, float] = 60.0,
        max_retries: int = 2,
        retry_methods: Sequence[str] = ("GET", "HEAD", "OPTIONS"),
        http_client: requests.Session | None = None,
    ) -> None:
        """Initialize the client.

        Args:
            api_key (str, optional): API key. Defaults to ULTRALYTICS_API_KEY then the configured credential provider. Pass an empty string to disable authentication.
            base_url (str): API base URL.
            timeout (float | tuple[float, float]): Request timeout in seconds, or (connect, read).
            max_retries (int): Retries for connection errors and retryable responses.
            retry_methods (Sequence[str]): HTTP methods safe to repeat after network errors or HTTP 408, 409, 429, and 5xx responses. Defaults to GET, HEAD, OPTIONS. Opt in only when the operation is safe to repeat and its request body can be resent.
            http_client (requests.Session, optional): Custom HTTP session, used as is without the configured response hooks.
        """
        resolved_api_key = _resolve_api_key(api_key)
        self._client = SyncAPIClient(
            api_key=resolved_api_key,
            base_url=base_url,
            timeout=timeout,
            max_retries=max_retries,
            retry_methods=retry_methods,
            http_client=http_client,
        )
        self.account = Account(self._client)
        self.billing = Billing(self._client)
        self.datasets = Datasets(self._client)
        self.deployments = Deployments(self._client)
        self.explore = Explore(self._client)
        self.images = Images(self._client)
        self.storage_integrations = StorageIntegrations(self._client)
        self.exports = Exports(self._client)
        self.models = Models(self._client)
        self.inference = Inference(self._client)
        self.projects = Projects(self._client)
        self.training = Training(self._client)
        self.lifecycle = Lifecycle(self._client)
        self.upload = Upload(self._client)
        self.agents = Agents(self._client)

    def close(self) -> None:
        """Close the underlying HTTP client."""
        self._client.close()

    def __enter__(self) -> Platform:  # noqa: PYI034
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: object,
    ) -> None:
        self.close()
