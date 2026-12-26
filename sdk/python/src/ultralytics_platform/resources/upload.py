# Ultralytics 🚀 AGPL-3.0 License - https://ultralytics.com/license

from __future__ import annotations

from collections.abc import Sequence
from typing import Any, cast

from .._client import (
    NOT_GIVEN,
    AsyncAPIClient,
    NotGiven,
    SyncAPIClient,
)
from ..types import (
    UploadCompleteResponse,
    UploadSignedUrlResponse,
)


class Upload:
    """Upload API operations."""

    def __init__(self, client: SyncAPIClient) -> None:
        self._client = client

    def complete(
        self,
        *,
        session_id: str,
        checksum: str | NotGiven = NOT_GIVEN,
        md5: str | NotGiven = NOT_GIVEN,
        parts: Sequence[dict[str, Any]] | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> UploadCompleteResponse:
        """Confirm file upload.

        Call this after uploading a file to the signed URL. A multipart upload sends its parts' ETags here to assemble the file. Dataset uploads are verified here, then processed by the dataset ingest endpoint.

        Args:
            session_id (str): Upload session ID from signed-url response
            checksum (str, optional): checksum request value.
            md5 (str, optional): Expected hexadecimal MD5 for a single PUT. Omit for multipart uploads.
            parts (Sequence[dict[str, Any]], optional): Every uploaded part of a multipart upload
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (UploadCompleteResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            UploadCompleteResponse,
            self._client.request(
                "POST",
                "/v1/upload/complete",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"sessionId": session_id, "checksum": checksum, "md5": md5, "parts": parts},
            ),
        )

    def signed_url(
        self,
        *,
        body: dict[str, Any],
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> UploadSignedUrlResponse:
        """Get a file upload URL.

        Generates a pre-signed URL for uploading a file directly to cloud storage. Upload the file with a PUT request to the returned URL and headers, then confirm it with the Confirm file upload operation. A file above 5 GiB returns `multipart` instead: PUT each part's bytes to its URL, then confirm the upload with every part's ETag response header. A dataset uploaded in one PUT can skip that call: the dataset ingest endpoint completes the upload when given the returned sessionId. Dataset upload URLs remain valid for 12 hours, are create-only, and filenames must end in .zip, .tar, .tar.gz, .tgz, or .ndjson — package loose images into an archive. Model filenames must end in .pt.

        Args:
            body (dict[str, Any]): Request body for generating a signed upload URL
                Valid body objects (? marks an optional key): {assetId, contentType, totalBytes, assetType: "datasets", filename} or {assetId, contentType, totalBytes, assetType: "models", filename}
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (UploadSignedUrlResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            UploadSignedUrlResponse,
            self._client.request(
                "POST",
                "/v1/upload/signed-url",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json=body,
            ),
        )


class AsyncUpload:
    """Asynchronous Upload API operations."""

    def __init__(self, client: AsyncAPIClient) -> None:
        self._client = client

    async def complete(
        self,
        *,
        session_id: str,
        checksum: str | NotGiven = NOT_GIVEN,
        md5: str | NotGiven = NOT_GIVEN,
        parts: Sequence[dict[str, Any]] | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> UploadCompleteResponse:
        """Confirm file upload.

        Call this after uploading a file to the signed URL. A multipart upload sends its parts' ETags here to assemble the file. Dataset uploads are verified here, then processed by the dataset ingest endpoint.

        Args:
            session_id (str): Upload session ID from signed-url response
            checksum (str, optional): checksum request value.
            md5 (str, optional): Expected hexadecimal MD5 for a single PUT. Omit for multipart uploads.
            parts (Sequence[dict[str, Any]], optional): Every uploaded part of a multipart upload
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (UploadCompleteResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            UploadCompleteResponse,
            await self._client.request(
                "POST",
                "/v1/upload/complete",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"sessionId": session_id, "checksum": checksum, "md5": md5, "parts": parts},
            ),
        )

    async def signed_url(
        self,
        *,
        body: dict[str, Any],
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> UploadSignedUrlResponse:
        """Get a file upload URL.

        Generates a pre-signed URL for uploading a file directly to cloud storage. Upload the file with a PUT request to the returned URL and headers, then confirm it with the Confirm file upload operation. A file above 5 GiB returns `multipart` instead: PUT each part's bytes to its URL, then confirm the upload with every part's ETag response header. A dataset uploaded in one PUT can skip that call: the dataset ingest endpoint completes the upload when given the returned sessionId. Dataset upload URLs remain valid for 12 hours, are create-only, and filenames must end in .zip, .tar, .tar.gz, .tgz, or .ndjson — package loose images into an archive. Model filenames must end in .pt.

        Args:
            body (dict[str, Any]): Request body for generating a signed upload URL
                Valid body objects (? marks an optional key): {assetId, contentType, totalBytes, assetType: "datasets", filename} or {assetId, contentType, totalBytes, assetType: "models", filename}
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (UploadSignedUrlResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            UploadSignedUrlResponse,
            await self._client.request(
                "POST",
                "/v1/upload/signed-url",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json=body,
            ),
        )
