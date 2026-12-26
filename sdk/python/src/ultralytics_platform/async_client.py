# Ultralytics 🚀 AGPL-3.0 License - https://ultralytics.com/license

from __future__ import annotations

from collections.abc import Sequence

import requests

from ._client import AsyncAPIClient, _resolve_api_key
from .resources import (
    AsyncAccount,
    AsyncAgents,
    AsyncBilling,
    AsyncDatasets,
    AsyncDeployments,
    AsyncExplore,
    AsyncExports,
    AsyncImages,
    AsyncInference,
    AsyncLifecycle,
    AsyncModels,
    AsyncProjects,
    AsyncStorageIntegrations,
    AsyncTraining,
    AsyncUpload,
)


class AsyncPlatform:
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
        self._client = AsyncAPIClient(
            api_key=resolved_api_key,
            base_url=base_url,
            timeout=timeout,
            max_retries=max_retries,
            retry_methods=retry_methods,
            http_client=http_client,
        )
        self.account = AsyncAccount(self._client)
        self.billing = AsyncBilling(self._client)
        self.datasets = AsyncDatasets(self._client)
        self.deployments = AsyncDeployments(self._client)
        self.explore = AsyncExplore(self._client)
        self.images = AsyncImages(self._client)
        self.storage_integrations = AsyncStorageIntegrations(self._client)
        self.exports = AsyncExports(self._client)
        self.models = AsyncModels(self._client)
        self.inference = AsyncInference(self._client)
        self.projects = AsyncProjects(self._client)
        self.training = AsyncTraining(self._client)
        self.lifecycle = AsyncLifecycle(self._client)
        self.upload = AsyncUpload(self._client)
        self.agents = AsyncAgents(self._client)

    async def close(self) -> None:
        """Close the underlying HTTP client."""
        await self._client.close()

    async def __aenter__(self) -> AsyncPlatform:  # noqa: PYI034
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: object,
    ) -> None:
        await self.close()
