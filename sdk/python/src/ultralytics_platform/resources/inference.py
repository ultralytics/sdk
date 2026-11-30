# Ultralytics 🚀 AGPL-3.0 License - https://ultralytics.com/license

from __future__ import annotations

from collections.abc import Sequence
from typing import BinaryIO, Literal, cast

import httpx

from .._client import (
    NOT_GIVEN,
    AsyncAPIClient,
    NotGiven,
    SyncAPIClient,
    _form_data,
)
from ..types import (
    InferencePredictResponse,
)


class Inference:
    """Inference API operations."""

    def __init__(self, client: SyncAPIClient) -> None:
        self._client = client

    def predict(
        self,
        *,
        model: Literal["vlm-2b", "vlm-4b"],
        file: BinaryIO,
        classes: Sequence[str],
        normalize: bool | NotGiven = NOT_GIVEN,
        timeout: float | httpx.Timeout | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> InferencePredictResponse:
        """Run a hosted model.

        Detects the classes you name in an image with a hosted vision-language model. Each successful image is billed to the API key's wallet.

        Args:
            model (Literal["vlm-2b", "vlm-4b"]): Hosted model
            file (BinaryIO): Image file
            classes (Sequence[str]): Class names to detect
            normalize (bool, optional): Return normalized coordinates
            timeout (float | httpx.Timeout, optional): Request timeout override.
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (InferencePredictResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            InferencePredictResponse,
            self._client.request(
                "POST",
                "/v1/predict",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                data=_form_data({"model": model, "classes": classes, "normalize": normalize}, multipart=True),
                files={"file": file},
            ),
        )


class AsyncInference:
    """Asynchronous Inference API operations."""

    def __init__(self, client: AsyncAPIClient) -> None:
        self._client = client

    async def predict(
        self,
        *,
        model: Literal["vlm-2b", "vlm-4b"],
        file: BinaryIO,
        classes: Sequence[str],
        normalize: bool | NotGiven = NOT_GIVEN,
        timeout: float | httpx.Timeout | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> InferencePredictResponse:
        """Run a hosted model.

        Detects the classes you name in an image with a hosted vision-language model. Each successful image is billed to the API key's wallet.

        Args:
            model (Literal["vlm-2b", "vlm-4b"]): Hosted model
            file (BinaryIO): Image file
            classes (Sequence[str]): Class names to detect
            normalize (bool, optional): Return normalized coordinates
            timeout (float | httpx.Timeout, optional): Request timeout override.
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (InferencePredictResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            InferencePredictResponse,
            await self._client.request(
                "POST",
                "/v1/predict",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                data=_form_data({"model": model, "classes": classes, "normalize": normalize}, multipart=True),
                files={"file": file},
            ),
        )
