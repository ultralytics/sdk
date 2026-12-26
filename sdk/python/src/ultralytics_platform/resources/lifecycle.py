# Ultralytics 🚀 AGPL-3.0 License - https://ultralytics.com/license

from __future__ import annotations

from typing import Any, Literal, cast

from .._client import (
    NOT_GIVEN,
    AsyncAPIClient,
    NotGiven,
    SyncAPIClient,
    _query_parameter,
)
from ..types import (
    LifecycleDeleteTrashResponse,
    LifecycleRestoreResponse,
    LifecycleTrashResponse,
)


class Lifecycle:
    """Lifecycle API operations."""

    def __init__(self, client: SyncAPIClient) -> None:
        self._client = client

    def trash(
        self,
        *,
        id: str | NotGiven = NOT_GIVEN,
        type: Literal["all", "project", "dataset", "model"] | NotGiven = NOT_GIVEN,
        page: int | NotGiven = NOT_GIVEN,
        limit: int | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> LifecycleTrashResponse:
        """View trash.

        Returns restorable trash, or previews affected models and permanently deleted deployments when id and type are provided. Trash expires after 30 days.

        Args:
            id (str, optional): Preview resources affected by deleting this model or project
            type (Literal["all", "project", "dataset", "model"], optional): type query parameter.
            page (int, optional): page query parameter.
            limit (int, optional): Items per page; 0 returns all
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (LifecycleTrashResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            LifecycleTrashResponse,
            self._client.request(
                "GET",
                "/v1/trash",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                params=[
                    *_query_parameter("id", id, style="form", explode=True),
                    *_query_parameter("type", type, style="form", explode=True),
                    *_query_parameter("page", page, style="form", explode=True),
                    *_query_parameter("limit", limit, style="form", explode=True),
                ],
            ),
        )

    def restore(
        self,
        *,
        id: str,
        type: Literal["project", "dataset", "model"],
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> LifecycleRestoreResponse:
        """Restore a trashed item.

        Restores a trashed project, dataset, or model before its retention period expires.

        Args:
            id (str): Trashed resource ID
            type (Literal["project", "dataset", "model"]): type request value.
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (LifecycleRestoreResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            LifecycleRestoreResponse,
            self._client.request(
                "POST",
                "/v1/trash",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"id": id, "type": type},
            ),
        )

    def delete_trash(
        self,
        *,
        body: dict[str, Any],
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> LifecycleDeleteTrashResponse:
        """Permanently delete trash.

        Permanently deletes one trashed resource or all workspace trash. This cannot be undone.

        Args:
            body (dict[str, Any]): Permanently delete one trashable resource or all workspace trash
                Valid body objects (? marks an optional key): {id, type: "project"|"dataset"|"model"} or {all: true}
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (LifecycleDeleteTrashResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            LifecycleDeleteTrashResponse,
            self._client.request(
                "DELETE",
                "/v1/trash",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json=body,
            ),
        )


class AsyncLifecycle:
    """Asynchronous Lifecycle API operations."""

    def __init__(self, client: AsyncAPIClient) -> None:
        self._client = client

    async def trash(
        self,
        *,
        id: str | NotGiven = NOT_GIVEN,
        type: Literal["all", "project", "dataset", "model"] | NotGiven = NOT_GIVEN,
        page: int | NotGiven = NOT_GIVEN,
        limit: int | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> LifecycleTrashResponse:
        """View trash.

        Returns restorable trash, or previews affected models and permanently deleted deployments when id and type are provided. Trash expires after 30 days.

        Args:
            id (str, optional): Preview resources affected by deleting this model or project
            type (Literal["all", "project", "dataset", "model"], optional): type query parameter.
            page (int, optional): page query parameter.
            limit (int, optional): Items per page; 0 returns all
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (LifecycleTrashResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            LifecycleTrashResponse,
            await self._client.request(
                "GET",
                "/v1/trash",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                params=[
                    *_query_parameter("id", id, style="form", explode=True),
                    *_query_parameter("type", type, style="form", explode=True),
                    *_query_parameter("page", page, style="form", explode=True),
                    *_query_parameter("limit", limit, style="form", explode=True),
                ],
            ),
        )

    async def restore(
        self,
        *,
        id: str,
        type: Literal["project", "dataset", "model"],
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> LifecycleRestoreResponse:
        """Restore a trashed item.

        Restores a trashed project, dataset, or model before its retention period expires.

        Args:
            id (str): Trashed resource ID
            type (Literal["project", "dataset", "model"]): type request value.
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (LifecycleRestoreResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            LifecycleRestoreResponse,
            await self._client.request(
                "POST",
                "/v1/trash",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"id": id, "type": type},
            ),
        )

    async def delete_trash(
        self,
        *,
        body: dict[str, Any],
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> LifecycleDeleteTrashResponse:
        """Permanently delete trash.

        Permanently deletes one trashed resource or all workspace trash. This cannot be undone.

        Args:
            body (dict[str, Any]): Permanently delete one trashable resource or all workspace trash
                Valid body objects (? marks an optional key): {id, type: "project"|"dataset"|"model"} or {all: true}
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (LifecycleDeleteTrashResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            LifecycleDeleteTrashResponse,
            await self._client.request(
                "DELETE",
                "/v1/trash",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json=body,
            ),
        )
