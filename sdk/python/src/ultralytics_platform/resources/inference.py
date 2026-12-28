# Ultralytics 🚀 AGPL-3.0 License - https://ultralytics.com/license

from __future__ import annotations

from collections.abc import Sequence
from typing import BinaryIO, Literal, cast

import httpx2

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
        model: Literal[
            "vlm-2b",
            "vlm-4b",
            "nemotron",
            "moondream",
            "wevisone",
            "lens",
            "florence2",
            "owlv2",
            "yoloe26x",
            "sam3",
            "sam3.1",
            "groundingdino",
            "gpt-6.3-astra",
            "gpt-6.2-sol",
            "gpt-6.1-terra",
            "claude-fable-5-2",
            "claude-opus-5-6",
            "claude-sonnet-5-6",
            "gemini-4-carbon",
            "gemini-4-neon",
            "grok-4.7",
            "glm-5.4",
            "kimi-k3",
            "kimi-k3.1-pro",
            "kimi-k3.2-flash",
            "muse-wonder-1.0",
            "muse-spark-1.3",
            "muse-ember-1.1",
            "mimo-v2.6-pro",
            "qwen4-max",
            "qwen4-35b-a3b",
            "gpt-6-luna",
            "claude-haiku-5-5",
            "gemini-4-hydrogen",
            "gemini-helium",
            "gemini-3.8-flash",
            "gemini-3.5-flash-lite",
            "glm-5.3-flash",
            "deepseek-flash",
            "mimo-v2.6-flash",
            "minimax-m3.1-flash",
            "minimax-m4",
            "hy4",
            "hy4-flash",
            "gemma",
        ],
        classes: Sequence[str],
        task: Literal["detect", "segment", "obb"] | NotGiven = NOT_GIVEN,
        file: BinaryIO | NotGiven = NOT_GIVEN,
        source: str | NotGiven = NOT_GIVEN,
        normalize: bool | NotGiven = NOT_GIVEN,
        timeout: float | httpx2.Timeout | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> InferencePredictResponse:
        """Predict with an annotation model.

        Detects the classes you name in an image with an annotation model: an Ultralytics-hosted one, or a vendor's (OpenAI, Anthropic, Google and others) on the vendor API key saved in your workspace. Gemma uses your Google Gemini API key. Send one image as a `file` of up to 4.5 MB, or as a `source`: its URL or base64. Each result has a name, class and box. Ultralytics VLMs also accept task=segment for a polygon and enclosing box, or task=obb for four box corners. Coordinates use original image pixels unless normalize=true. Each successful image is billed to the API key's wallet, unless the model is free.

        Args:
            model (Literal["vlm-2b", "vlm-4b", "nemotron", "moondream", "wevisone", "lens", "florence2", "owlv2", "yoloe26x", "sam3", "sam3.1", "groundingdino", "gpt-6.3-astra", "gpt-6.2-sol", "gpt-6.1-terra", "claude-fable-5-2", "claude-opus-5-6", "claude-sonnet-5-6", "gemini-4-carbon", "gemini-4-neon", "grok-4.7", "glm-5.4", "kimi-k3", "kimi-k3.1-pro", "kimi-k3.2-flash", "muse-wonder-1.0", "muse-spark-1.3", "muse-ember-1.1", "mimo-v2.6-pro", "qwen4-max", "qwen4-35b-a3b", "gpt-6-luna", "claude-haiku-5-5", "gemini-4-hydrogen", "gemini-helium", "gemini-3.8-flash", "gemini-3.5-flash-lite", "glm-5.3-flash", "deepseek-flash", "mimo-v2.6-flash", "minimax-m3.1-flash", "minimax-m4", "hy4", "hy4-flash", "gemma"]): Annotation model
            task (Literal["detect", "segment", "obb"], optional): Output geometry. Segment and OBB require an Ultralytics VLM.
            file (BinaryIO, optional): Image file; send this or `source`
            source (str, optional): Image URL or base64-encoded image, plain or as a data URL
            classes (Sequence[str]): Class names to detect, one `classes` field per name; a single field may hold a list (`person, bus` or `["person", "bus"]`)
            normalize (bool, optional): Return normalized coordinates
            timeout (float | httpx2.Timeout, optional): Request timeout override.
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
                data=_form_data(
                    {"model": model, "task": task, "source": source, "classes": classes, "normalize": normalize},
                    multipart=True,
                ),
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
        model: Literal[
            "vlm-2b",
            "vlm-4b",
            "nemotron",
            "moondream",
            "wevisone",
            "lens",
            "florence2",
            "owlv2",
            "yoloe26x",
            "sam3",
            "sam3.1",
            "groundingdino",
            "gpt-6.3-astra",
            "gpt-6.2-sol",
            "gpt-6.1-terra",
            "claude-fable-5-2",
            "claude-opus-5-6",
            "claude-sonnet-5-6",
            "gemini-4-carbon",
            "gemini-4-neon",
            "grok-4.7",
            "glm-5.4",
            "kimi-k3",
            "kimi-k3.1-pro",
            "kimi-k3.2-flash",
            "muse-wonder-1.0",
            "muse-spark-1.3",
            "muse-ember-1.1",
            "mimo-v2.6-pro",
            "qwen4-max",
            "qwen4-35b-a3b",
            "gpt-6-luna",
            "claude-haiku-5-5",
            "gemini-4-hydrogen",
            "gemini-helium",
            "gemini-3.8-flash",
            "gemini-3.5-flash-lite",
            "glm-5.3-flash",
            "deepseek-flash",
            "mimo-v2.6-flash",
            "minimax-m3.1-flash",
            "minimax-m4",
            "hy4",
            "hy4-flash",
            "gemma",
        ],
        classes: Sequence[str],
        task: Literal["detect", "segment", "obb"] | NotGiven = NOT_GIVEN,
        file: BinaryIO | NotGiven = NOT_GIVEN,
        source: str | NotGiven = NOT_GIVEN,
        normalize: bool | NotGiven = NOT_GIVEN,
        timeout: float | httpx2.Timeout | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> InferencePredictResponse:
        """Predict with an annotation model.

        Detects the classes you name in an image with an annotation model: an Ultralytics-hosted one, or a vendor's (OpenAI, Anthropic, Google and others) on the vendor API key saved in your workspace. Gemma uses your Google Gemini API key. Send one image as a `file` of up to 4.5 MB, or as a `source`: its URL or base64. Each result has a name, class and box. Ultralytics VLMs also accept task=segment for a polygon and enclosing box, or task=obb for four box corners. Coordinates use original image pixels unless normalize=true. Each successful image is billed to the API key's wallet, unless the model is free.

        Args:
            model (Literal["vlm-2b", "vlm-4b", "nemotron", "moondream", "wevisone", "lens", "florence2", "owlv2", "yoloe26x", "sam3", "sam3.1", "groundingdino", "gpt-6.3-astra", "gpt-6.2-sol", "gpt-6.1-terra", "claude-fable-5-2", "claude-opus-5-6", "claude-sonnet-5-6", "gemini-4-carbon", "gemini-4-neon", "grok-4.7", "glm-5.4", "kimi-k3", "kimi-k3.1-pro", "kimi-k3.2-flash", "muse-wonder-1.0", "muse-spark-1.3", "muse-ember-1.1", "mimo-v2.6-pro", "qwen4-max", "qwen4-35b-a3b", "gpt-6-luna", "claude-haiku-5-5", "gemini-4-hydrogen", "gemini-helium", "gemini-3.8-flash", "gemini-3.5-flash-lite", "glm-5.3-flash", "deepseek-flash", "mimo-v2.6-flash", "minimax-m3.1-flash", "minimax-m4", "hy4", "hy4-flash", "gemma"]): Annotation model
            task (Literal["detect", "segment", "obb"], optional): Output geometry. Segment and OBB require an Ultralytics VLM.
            file (BinaryIO, optional): Image file; send this or `source`
            source (str, optional): Image URL or base64-encoded image, plain or as a data URL
            classes (Sequence[str]): Class names to detect, one `classes` field per name; a single field may hold a list (`person, bus` or `["person", "bus"]`)
            normalize (bool, optional): Return normalized coordinates
            timeout (float | httpx2.Timeout, optional): Request timeout override.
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
                data=_form_data(
                    {"model": model, "task": task, "source": source, "classes": classes, "normalize": normalize},
                    multipart=True,
                ),
                files={"file": file},
            ),
        )
