# Ultralytics 🚀 AGPL-3.0 License - https://ultralytics.com/license

from __future__ import annotations

from collections.abc import Sequence
from typing import Any, Literal, cast

import httpx2

from .._client import (
    NOT_GIVEN,
    AsyncAPIClient,
    NotGiven,
    SyncAPIClient,
    _path_parameter,
    _query_parameter,
)
from ..types import (
    ImagesDeleteBulkResponse,
    ImagesDeleteResponse,
    ImagesFindSimilarImagesResponse,
    ImagesPredictResponse,
    ImagesRetrieveResponse,
    ImagesUpdateBulkResponse,
    ImagesUpdateResponse,
    ImagesUrlsResponse,
)


class Images:
    """Images API operations."""

    def __init__(self, client: SyncAPIClient) -> None:
        self._client = client

    def retrieve(
        self, image_id: str, timeout: float | httpx2.Timeout | None = None, extra_headers: dict[str, str] | None = None
    ) -> ImagesRetrieveResponse:
        """Get an image.

        Returns the image fields, custom metadata, annotations, and dataset class names.

        Args:
            image_id (str): Image ID
            timeout (float | httpx2.Timeout, optional): Request timeout override.
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (ImagesRetrieveResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            ImagesRetrieveResponse,
            self._client.request(
                "GET",
                f"/v1/images/{_path_parameter(image_id, explode=False, allow_reserved=False)}",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
            ),
        )

    def update(
        self,
        image_id: str,
        *,
        body: dict[str, Any],
        timeout: float | httpx2.Timeout | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> ImagesUpdateResponse:
        """Update an image.

        Replaces either custom metadata, for example `{"metadata":{"location":"strasbourg"}}`, or annotations. Use one consistent flat keypoint shape: pairs `[x1, y1, x2, y2]` or triples `[x1, y1, visibility1, x2, y2, visibility2]`.

        Args:
            image_id (str): Image ID
            body (dict[str, Any]): Replace labels for an image Or Replace custom metadata for an image
                Valid body objects (? marks an optional key): {labels} or {metadata}
            timeout (float | httpx2.Timeout, optional): Request timeout override.
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (ImagesUpdateResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            ImagesUpdateResponse,
            self._client.request(
                "PATCH",
                f"/v1/images/{_path_parameter(image_id, explode=False, allow_reserved=False)}",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json=body,
            ),
        )

    def delete(
        self, image_id: str, timeout: float | httpx2.Timeout | None = None, extra_headers: dict[str, str] | None = None
    ) -> ImagesDeleteResponse:
        """Permanently delete an image.

        Permanently deletes one image and its associated labels from a dataset.

        Args:
            image_id (str): Image ID
            timeout (float | httpx2.Timeout, optional): Request timeout override.
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (ImagesDeleteResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            ImagesDeleteResponse,
            self._client.request(
                "DELETE",
                f"/v1/images/{_path_parameter(image_id, explode=False, allow_reserved=False)}",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
            ),
        )

    def predict(
        self,
        image_id: str,
        *,
        model_id: str
        | Literal[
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
        visual_prompts: Sequence[dict[str, Any]] | NotGiven = NOT_GIVEN,
        reference_image_id: str | NotGiven = NOT_GIVEN,
        confidence: float | NotGiven = NOT_GIVEN,
        iou: float | NotGiven = NOT_GIVEN,
        class_mapping: Sequence[int | None] | NotGiven = NOT_GIVEN,
        timeout: float | httpx2.Timeout | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> ImagesPredictResponse:
        """Auto-annotate an image.

        Generates label predictions using a YOLO model (ul:// URI) or an offered annotation model. Without visualPrompts, hosted models detect the dataset classes (1–200) using model-specific thresholds and return no confidence scores. With visualPrompts, yoloe26x uses up to 200 labels on this image, or on `referenceImageId` in the same dataset, (bbox, segments, or obb) as seeds for detection, segmentation or mask-derived oriented boxes, preserves polygon shape as a visual mask, uses confidence and applies class-aware IoU suppression to the capped model output, and returns scores with the seed dataset class IDs. Reaching the detection cap returns partial=true; more objects may exist. Truncated generative output returns only complete boxes with partial=true; objects or classes may be missing. Depth datasets are rejected because dense maps cannot be converted to annotations. With an API key, each successful image from an annotation model is billed to the wallet of the dataset's workspace, as Batch Annotation is, unless the model is free.

        Args:
            image_id (str): Image ID
            model_id (str | Literal["vlm-2b", "vlm-4b", "nemotron", "moondream", "wevisone", "lens", "florence2", "owlv2", "yoloe26x", "sam3", "sam3.1", "groundingdino", "gpt-6.3-astra", "gpt-6.2-sol", "gpt-6.1-terra", "claude-fable-5-2", "claude-opus-5-6", "claude-sonnet-5-6", "gemini-4-carbon", "gemini-4-neon", "grok-4.7", "glm-5.4", "kimi-k3", "kimi-k3.1-pro", "kimi-k3.2-flash", "muse-wonder-1.0", "muse-spark-1.3", "muse-ember-1.1", "mimo-v2.6-pro", "qwen4-max", "qwen4-35b-a3b", "gpt-6-luna", "claude-haiku-5-5", "gemini-4-hydrogen", "gemini-helium", "gemini-3.8-flash", "gemini-3.5-flash-lite", "glm-5.3-flash", "deepseek-flash", "mimo-v2.6-flash", "minimax-m3.1-flash", "minimax-m4", "hy4", "hy4-flash", "gemma"]): modelId request value.
            visual_prompts (Sequence[dict[str, Any]], optional): Seed labels (bbox, segments, or obb) for yoloe26x detection, segmentation or mask-derived OBB; classId is the dataset class index
            reference_image_id (str, optional): Dataset image the visual prompts are drawn on, when not the predicted image; required for batch annotation
            confidence (float, optional): Confidence threshold
            iou (float, optional): IoU threshold for non-maximum suppression
            class_mapping (Sequence[int | None], optional): Dataset class index for each model class, or null to drop it
            timeout (float | httpx2.Timeout, optional): Request timeout override.
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (ImagesPredictResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            ImagesPredictResponse,
            self._client.request(
                "POST",
                f"/v1/images/{_path_parameter(image_id, explode=False, allow_reserved=False)}/predict",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={
                    "modelId": model_id,
                    "visualPrompts": visual_prompts,
                    "referenceImageId": reference_image_id,
                    "confidence": confidence,
                    "iou": iou,
                    "classMapping": class_mapping,
                },
            ),
        )

    def find_similar_images(
        self,
        image_id: str,
        *,
        license: str | NotGiven = NOT_GIVEN,
        public_only: Literal["true", "false"] | NotGiven = NOT_GIVEN,
        include_source_dataset: Literal["true", "false"] | NotGiven = NOT_GIVEN,
        timeout: float | httpx2.Timeout | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> ImagesFindSimilarImagesResponse:
        """Find similar images.

        Returns visually similar images from public datasets and your own and team datasets, with their similarity score, source dataset, and license, automatically embedding the query image when needed. By default, excludes the source dataset and datasets containing copies of the query image. Set includeSourceDataset=true to include those datasets. Copies of the query image remain excluded.

        Args:
            image_id (str): Image ID
            license (str, optional): Comma-separated dataset licenses to match; None matches datasets without a license
            public_only (Literal["true", "false"], optional): Search public datasets alone; by default your own and your teams' private datasets are searched too
            include_source_dataset (Literal["true", "false"], optional): Include the source dataset and datasets containing copies of the query image; query copies remain excluded
            timeout (float | httpx2.Timeout, optional): Request timeout override.
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (ImagesFindSimilarImagesResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            ImagesFindSimilarImagesResponse,
            self._client.request(
                "GET",
                f"/v1/images/{_path_parameter(image_id, explode=False, allow_reserved=False)}/similar",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                params=[
                    *_query_parameter("license", license, style="form", explode=True),
                    *_query_parameter("publicOnly", public_only, style="form", explode=True),
                    *_query_parameter("includeSourceDataset", include_source_dataset, style="form", explode=True),
                ],
            ),
        )

    def update_bulk(
        self,
        *,
        split: Literal["train", "val", "test"],
        image_ids: Sequence[str] | NotGiven = NOT_GIVEN,
        where: dict[str, Any] | NotGiven = NOT_GIVEN,
        sample: dict[str, Any] | NotGiven = NOT_GIVEN,
        conflict_policy: Literal["skip", "keep_both", "replace"] | NotGiven = NOT_GIVEN,
        timeout: float | httpx2.Timeout | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> ImagesUpdateBulkResponse:
        """Move images to a different split.

        Moves images to a target split (train, val, or test). Use imageIds or an ordered where batch for up to 1000 images, continuing with where.cursor set to nextCursor until absent. For a random subset, pass sample with where for up to 5000 images in one transaction, with where.split set to the source split since images already in the target count too. Filename and content conflicts require one basket-wide skip, keep-both, or replace policy.

        Args:
            image_ids (Sequence[str], optional): imageIds request value.
            where (dict[str, Any], optional): Instead of imageIds, use {"owner":"OWNER","dataset":"SOURCE","labels":"all|labeled|unlabeled"} to match live, error-free images. Optional split and classId. Ordered batches use ascending image IDs with optional cursor and limit (max 1000).
            sample (dict[str, Any], optional): With where, act on exactly size images in the same stable shuffle as sort=random, e.g. {"size":25,"total":100}. Get total by listing images with the same filters and hasError=false (CLI has_error=false). A changed count aborts the request. Omit limit and cursor.
            split (Literal["train", "val", "test"]): Target split
            conflict_policy (Literal["skip", "keep_both", "replace"], optional): How to handle filename or content conflicts
            timeout (float | httpx2.Timeout, optional): Request timeout override.
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (ImagesUpdateBulkResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            ImagesUpdateBulkResponse,
            self._client.request(
                "PATCH",
                "/v1/images/bulk",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={
                    "imageIds": image_ids,
                    "where": where,
                    "sample": sample,
                    "split": split,
                    "conflictPolicy": conflict_policy,
                },
            ),
        )

    def delete_bulk(
        self,
        *,
        image_ids: Sequence[str] | NotGiven = NOT_GIVEN,
        where: dict[str, Any] | NotGiven = NOT_GIVEN,
        sample: dict[str, Any] | NotGiven = NOT_GIVEN,
        timeout: float | httpx2.Timeout | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> ImagesDeleteBulkResponse:
        """Permanently delete dataset images.

        Deletes multiple images and their annotations from the dataset. Removes files from storage in the background. Use imageIds or an ordered where batch for up to 1000 images, continuing with where.cursor set to nextCursor until absent. For a random subset, pass sample with where for up to 5000 images in one transaction.

        Args:
            image_ids (Sequence[str], optional): imageIds request value.
            where (dict[str, Any], optional): Instead of imageIds, use {"owner":"OWNER","dataset":"SOURCE","labels":"all|labeled|unlabeled"} to match live, error-free images. Optional split and classId. Ordered batches use ascending image IDs with optional cursor and limit (max 1000).
            sample (dict[str, Any], optional): With where, act on exactly size images in the same stable shuffle as sort=random, e.g. {"size":25,"total":100}. Get total by listing images with the same filters and hasError=false (CLI has_error=false). A changed count aborts the request. Omit limit and cursor.
            timeout (float | httpx2.Timeout, optional): Request timeout override.
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (ImagesDeleteBulkResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            ImagesDeleteBulkResponse,
            self._client.request(
                "DELETE",
                "/v1/images/bulk",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"imageIds": image_ids, "where": where, "sample": sample},
            ),
        )

    def urls(
        self,
        *,
        image_ids: Sequence[str],
        timeout: float | httpx2.Timeout | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> ImagesUrlsResponse:
        """Get signed image URLs.

        Returns temporary signed URLs for the requested image IDs.

        Args:
            image_ids (Sequence[str]): imageIds request value.
            timeout (float | httpx2.Timeout, optional): Request timeout override.
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (ImagesUrlsResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            ImagesUrlsResponse,
            self._client.request(
                "POST",
                "/v1/images/urls",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"imageIds": image_ids},
            ),
        )


class AsyncImages:
    """Asynchronous Images API operations."""

    def __init__(self, client: AsyncAPIClient) -> None:
        self._client = client

    async def retrieve(
        self, image_id: str, timeout: float | httpx2.Timeout | None = None, extra_headers: dict[str, str] | None = None
    ) -> ImagesRetrieveResponse:
        """Get an image.

        Returns the image fields, custom metadata, annotations, and dataset class names.

        Args:
            image_id (str): Image ID
            timeout (float | httpx2.Timeout, optional): Request timeout override.
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (ImagesRetrieveResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            ImagesRetrieveResponse,
            await self._client.request(
                "GET",
                f"/v1/images/{_path_parameter(image_id, explode=False, allow_reserved=False)}",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
            ),
        )

    async def update(
        self,
        image_id: str,
        *,
        body: dict[str, Any],
        timeout: float | httpx2.Timeout | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> ImagesUpdateResponse:
        """Update an image.

        Replaces either custom metadata, for example `{"metadata":{"location":"strasbourg"}}`, or annotations. Use one consistent flat keypoint shape: pairs `[x1, y1, x2, y2]` or triples `[x1, y1, visibility1, x2, y2, visibility2]`.

        Args:
            image_id (str): Image ID
            body (dict[str, Any]): Replace labels for an image Or Replace custom metadata for an image
                Valid body objects (? marks an optional key): {labels} or {metadata}
            timeout (float | httpx2.Timeout, optional): Request timeout override.
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (ImagesUpdateResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            ImagesUpdateResponse,
            await self._client.request(
                "PATCH",
                f"/v1/images/{_path_parameter(image_id, explode=False, allow_reserved=False)}",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json=body,
            ),
        )

    async def delete(
        self, image_id: str, timeout: float | httpx2.Timeout | None = None, extra_headers: dict[str, str] | None = None
    ) -> ImagesDeleteResponse:
        """Permanently delete an image.

        Permanently deletes one image and its associated labels from a dataset.

        Args:
            image_id (str): Image ID
            timeout (float | httpx2.Timeout, optional): Request timeout override.
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (ImagesDeleteResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            ImagesDeleteResponse,
            await self._client.request(
                "DELETE",
                f"/v1/images/{_path_parameter(image_id, explode=False, allow_reserved=False)}",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
            ),
        )

    async def predict(
        self,
        image_id: str,
        *,
        model_id: str
        | Literal[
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
        visual_prompts: Sequence[dict[str, Any]] | NotGiven = NOT_GIVEN,
        reference_image_id: str | NotGiven = NOT_GIVEN,
        confidence: float | NotGiven = NOT_GIVEN,
        iou: float | NotGiven = NOT_GIVEN,
        class_mapping: Sequence[int | None] | NotGiven = NOT_GIVEN,
        timeout: float | httpx2.Timeout | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> ImagesPredictResponse:
        """Auto-annotate an image.

        Generates label predictions using a YOLO model (ul:// URI) or an offered annotation model. Without visualPrompts, hosted models detect the dataset classes (1–200) using model-specific thresholds and return no confidence scores. With visualPrompts, yoloe26x uses up to 200 labels on this image, or on `referenceImageId` in the same dataset, (bbox, segments, or obb) as seeds for detection, segmentation or mask-derived oriented boxes, preserves polygon shape as a visual mask, uses confidence and applies class-aware IoU suppression to the capped model output, and returns scores with the seed dataset class IDs. Reaching the detection cap returns partial=true; more objects may exist. Truncated generative output returns only complete boxes with partial=true; objects or classes may be missing. Depth datasets are rejected because dense maps cannot be converted to annotations. With an API key, each successful image from an annotation model is billed to the wallet of the dataset's workspace, as Batch Annotation is, unless the model is free.

        Args:
            image_id (str): Image ID
            model_id (str | Literal["vlm-2b", "vlm-4b", "nemotron", "moondream", "wevisone", "lens", "florence2", "owlv2", "yoloe26x", "sam3", "sam3.1", "groundingdino", "gpt-6.3-astra", "gpt-6.2-sol", "gpt-6.1-terra", "claude-fable-5-2", "claude-opus-5-6", "claude-sonnet-5-6", "gemini-4-carbon", "gemini-4-neon", "grok-4.7", "glm-5.4", "kimi-k3", "kimi-k3.1-pro", "kimi-k3.2-flash", "muse-wonder-1.0", "muse-spark-1.3", "muse-ember-1.1", "mimo-v2.6-pro", "qwen4-max", "qwen4-35b-a3b", "gpt-6-luna", "claude-haiku-5-5", "gemini-4-hydrogen", "gemini-helium", "gemini-3.8-flash", "gemini-3.5-flash-lite", "glm-5.3-flash", "deepseek-flash", "mimo-v2.6-flash", "minimax-m3.1-flash", "minimax-m4", "hy4", "hy4-flash", "gemma"]): modelId request value.
            visual_prompts (Sequence[dict[str, Any]], optional): Seed labels (bbox, segments, or obb) for yoloe26x detection, segmentation or mask-derived OBB; classId is the dataset class index
            reference_image_id (str, optional): Dataset image the visual prompts are drawn on, when not the predicted image; required for batch annotation
            confidence (float, optional): Confidence threshold
            iou (float, optional): IoU threshold for non-maximum suppression
            class_mapping (Sequence[int | None], optional): Dataset class index for each model class, or null to drop it
            timeout (float | httpx2.Timeout, optional): Request timeout override.
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (ImagesPredictResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            ImagesPredictResponse,
            await self._client.request(
                "POST",
                f"/v1/images/{_path_parameter(image_id, explode=False, allow_reserved=False)}/predict",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={
                    "modelId": model_id,
                    "visualPrompts": visual_prompts,
                    "referenceImageId": reference_image_id,
                    "confidence": confidence,
                    "iou": iou,
                    "classMapping": class_mapping,
                },
            ),
        )

    async def find_similar_images(
        self,
        image_id: str,
        *,
        license: str | NotGiven = NOT_GIVEN,
        public_only: Literal["true", "false"] | NotGiven = NOT_GIVEN,
        include_source_dataset: Literal["true", "false"] | NotGiven = NOT_GIVEN,
        timeout: float | httpx2.Timeout | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> ImagesFindSimilarImagesResponse:
        """Find similar images.

        Returns visually similar images from public datasets and your own and team datasets, with their similarity score, source dataset, and license, automatically embedding the query image when needed. By default, excludes the source dataset and datasets containing copies of the query image. Set includeSourceDataset=true to include those datasets. Copies of the query image remain excluded.

        Args:
            image_id (str): Image ID
            license (str, optional): Comma-separated dataset licenses to match; None matches datasets without a license
            public_only (Literal["true", "false"], optional): Search public datasets alone; by default your own and your teams' private datasets are searched too
            include_source_dataset (Literal["true", "false"], optional): Include the source dataset and datasets containing copies of the query image; query copies remain excluded
            timeout (float | httpx2.Timeout, optional): Request timeout override.
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (ImagesFindSimilarImagesResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            ImagesFindSimilarImagesResponse,
            await self._client.request(
                "GET",
                f"/v1/images/{_path_parameter(image_id, explode=False, allow_reserved=False)}/similar",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                params=[
                    *_query_parameter("license", license, style="form", explode=True),
                    *_query_parameter("publicOnly", public_only, style="form", explode=True),
                    *_query_parameter("includeSourceDataset", include_source_dataset, style="form", explode=True),
                ],
            ),
        )

    async def update_bulk(
        self,
        *,
        split: Literal["train", "val", "test"],
        image_ids: Sequence[str] | NotGiven = NOT_GIVEN,
        where: dict[str, Any] | NotGiven = NOT_GIVEN,
        sample: dict[str, Any] | NotGiven = NOT_GIVEN,
        conflict_policy: Literal["skip", "keep_both", "replace"] | NotGiven = NOT_GIVEN,
        timeout: float | httpx2.Timeout | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> ImagesUpdateBulkResponse:
        """Move images to a different split.

        Moves images to a target split (train, val, or test). Use imageIds or an ordered where batch for up to 1000 images, continuing with where.cursor set to nextCursor until absent. For a random subset, pass sample with where for up to 5000 images in one transaction, with where.split set to the source split since images already in the target count too. Filename and content conflicts require one basket-wide skip, keep-both, or replace policy.

        Args:
            image_ids (Sequence[str], optional): imageIds request value.
            where (dict[str, Any], optional): Instead of imageIds, use {"owner":"OWNER","dataset":"SOURCE","labels":"all|labeled|unlabeled"} to match live, error-free images. Optional split and classId. Ordered batches use ascending image IDs with optional cursor and limit (max 1000).
            sample (dict[str, Any], optional): With where, act on exactly size images in the same stable shuffle as sort=random, e.g. {"size":25,"total":100}. Get total by listing images with the same filters and hasError=false (CLI has_error=false). A changed count aborts the request. Omit limit and cursor.
            split (Literal["train", "val", "test"]): Target split
            conflict_policy (Literal["skip", "keep_both", "replace"], optional): How to handle filename or content conflicts
            timeout (float | httpx2.Timeout, optional): Request timeout override.
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (ImagesUpdateBulkResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            ImagesUpdateBulkResponse,
            await self._client.request(
                "PATCH",
                "/v1/images/bulk",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={
                    "imageIds": image_ids,
                    "where": where,
                    "sample": sample,
                    "split": split,
                    "conflictPolicy": conflict_policy,
                },
            ),
        )

    async def delete_bulk(
        self,
        *,
        image_ids: Sequence[str] | NotGiven = NOT_GIVEN,
        where: dict[str, Any] | NotGiven = NOT_GIVEN,
        sample: dict[str, Any] | NotGiven = NOT_GIVEN,
        timeout: float | httpx2.Timeout | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> ImagesDeleteBulkResponse:
        """Permanently delete dataset images.

        Deletes multiple images and their annotations from the dataset. Removes files from storage in the background. Use imageIds or an ordered where batch for up to 1000 images, continuing with where.cursor set to nextCursor until absent. For a random subset, pass sample with where for up to 5000 images in one transaction.

        Args:
            image_ids (Sequence[str], optional): imageIds request value.
            where (dict[str, Any], optional): Instead of imageIds, use {"owner":"OWNER","dataset":"SOURCE","labels":"all|labeled|unlabeled"} to match live, error-free images. Optional split and classId. Ordered batches use ascending image IDs with optional cursor and limit (max 1000).
            sample (dict[str, Any], optional): With where, act on exactly size images in the same stable shuffle as sort=random, e.g. {"size":25,"total":100}. Get total by listing images with the same filters and hasError=false (CLI has_error=false). A changed count aborts the request. Omit limit and cursor.
            timeout (float | httpx2.Timeout, optional): Request timeout override.
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (ImagesDeleteBulkResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            ImagesDeleteBulkResponse,
            await self._client.request(
                "DELETE",
                "/v1/images/bulk",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"imageIds": image_ids, "where": where, "sample": sample},
            ),
        )

    async def urls(
        self,
        *,
        image_ids: Sequence[str],
        timeout: float | httpx2.Timeout | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> ImagesUrlsResponse:
        """Get signed image URLs.

        Returns temporary signed URLs for the requested image IDs.

        Args:
            image_ids (Sequence[str]): imageIds request value.
            timeout (float | httpx2.Timeout, optional): Request timeout override.
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (ImagesUrlsResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            ImagesUrlsResponse,
            await self._client.request(
                "POST",
                "/v1/images/urls",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"imageIds": image_ids},
            ),
        )
