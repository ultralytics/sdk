# Ultralytics 🚀 AGPL-3.0 License - https://ultralytics.com/license

from __future__ import annotations

from collections.abc import Sequence
from typing import Any, Literal, cast

from .._client import (
    NOT_GIVEN,
    AsyncAPIClient,
    NotGiven,
    SyncAPIClient,
    _path_parameter,
    _query_parameter,
)
from ..types import (
    DatasetsAdoptImagesResponse,
    DatasetsBatchResponse,
    DatasetsClassStatsResponse,
    DatasetsCloneResponse,
    DatasetsClusteringResponse,
    DatasetsCompareResponse,
    DatasetsCreateBatchResponse,
    DatasetsCreateEmbeddingsResponse,
    DatasetsCreateExportResponse,
    DatasetsCreateResponse,
    DatasetsDeleteBatchResponse,
    DatasetsDeleteClassesResponse,
    DatasetsDeleteEmbeddingsResponse,
    DatasetsDeleteResponse,
    DatasetsEmbeddingsResponse,
    DatasetsExportResponse,
    DatasetsImagesResponse,
    DatasetsImportCvatResponse,
    DatasetsImportLabelStudioResponse,
    DatasetsImportRoboflowResponse,
    DatasetsIngestResponse,
    DatasetsListResponse,
    DatasetsMergeClassesResponse,
    DatasetsModelsResponse,
    DatasetsPreviewCvatResponse,
    DatasetsPreviewLabelStudioResponse,
    DatasetsPreviewRoboflowResponse,
    DatasetsRedistributeSplitsResponse,
    DatasetsRestoreResponse,
    DatasetsRetrieveResponse,
    DatasetsSelectedImagesResponse,
    DatasetsUpdateExportResponse,
    DatasetsUpdateResponse,
)


class Datasets:
    """Datasets API operations."""

    def __init__(self, client: SyncAPIClient) -> None:
        self._client = client

    def class_stats(
        self,
        owner: str,
        dataset: str,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsClassStatsResponse:
        """Get dataset statistics.

        Returns class counts, image distributions, and annotation heatmaps.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsClassStatsResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsClassStatsResponse,
            self._client.request(
                "GET",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/class-stats",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
            ),
        )

    def delete_classes(
        self,
        owner: str,
        dataset: str,
        *,
        class_ids: Sequence[int],
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsDeleteClassesResponse:
        """Delete dataset classes.

        Deletes annotations in the selected classes, removes the classes, and shifts remaining class IDs.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            class_ids (Sequence[int]): classIds request value.
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsDeleteClassesResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsDeleteClassesResponse,
            self._client.request(
                "POST",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/classes/delete",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"classIds": class_ids},
            ),
        )

    def merge_classes(
        self,
        owner: str,
        dataset: str,
        *,
        source_class_ids: Sequence[int],
        target_class_id: int,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsMergeClassesResponse:
        """Merge dataset classes.

        Reassigns annotations to one target class and removes the source classes.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            source_class_ids (Sequence[int]): sourceClassIds request value.
            target_class_id (int): targetClassId request value.
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsMergeClassesResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsMergeClassesResponse,
            self._client.request(
                "POST",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/classes/merge",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"sourceClassIds": source_class_ids, "targetClassId": target_class_id},
            ),
        )

    def clone(
        self,
        owner: str,
        dataset: str,
        *,
        name: str | NotGiven = NOT_GIVEN,
        dataset_body: str | NotGiven = NOT_GIVEN,
        description: str | NotGiven = NOT_GIVEN,
        visibility: Literal["public", "private"] | NotGiven = NOT_GIVEN,
        license: Literal[
            "None",
            "CC0-1.0",
            "PDM-1.0",
            "CC-BY-2.5",
            "CC-BY-3.0",
            "CC-BY-4.0",
            "CC-BY-NC-2.0",
            "CC-BY-NC-3.0",
            "CC-BY-NC-4.0",
            "CC-BY-SA-3.0",
            "CC-BY-SA-4.0",
            "CC-BY-NC-SA-3.0",
            "CC-BY-NC-SA-4.0",
            "CC-BY-ND-4.0",
            "CC-BY-NC-ND-2.0",
            "CC-BY-NC-ND-4.0",
            "Apache-2.0",
            "MIT",
            "BSD-3-Clause",
            "AGPL-3.0",
            "GPL-2.0",
            "GPL-3.0",
            "LGPL-3.0",
            "ODbL-1.0",
            "DbCL-1.0",
            "Research-Only",
            "Other",
        ]
        | NotGiven = NOT_GIVEN,
        owner_body: str | NotGiven = NOT_GIVEN,
        splits: Sequence[Literal["train", "val", "test"]] | NotGiven = NOT_GIVEN,
        version: int | NotGiven = NOT_GIVEN,
        image_ids: Sequence[str] | NotGiven = NOT_GIVEN,
        annotations: bool | NotGiven = NOT_GIVEN,
        into: str | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsCloneResponse:
        """Clone a dataset.

        Copies an accessible dataset, or selected splits, a saved version, or selected images of it, into your workspace or into a dataset you own.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            name (str, optional): name request value.
            dataset_body (str, optional): Name for the cloned dataset
            description (str, optional): description request value.
            visibility (Literal["public", "private"], optional): Resource visibility
            license (Literal["None", "CC0-1.0", "PDM-1.0", "CC-BY-2.5", "CC-BY-3.0", "CC-BY-4.0", "CC-BY-NC-2.0", "CC-BY-NC-3.0", "CC-BY-NC-4.0", "CC-BY-SA-3.0", "CC-BY-SA-4.0", "CC-BY-NC-SA-3.0", "CC-BY-NC-SA-4.0", "CC-BY-ND-4.0", "CC-BY-NC-ND-2.0", "CC-BY-NC-ND-4.0", "Apache-2.0", "MIT", "BSD-3-Clause", "AGPL-3.0", "GPL-2.0", "GPL-3.0", "LGPL-3.0", "ODbL-1.0", "DbCL-1.0", "Research-Only", "Other"], optional): Dataset license identifier
            owner_body (str, optional): Destination owner
            splits (Sequence[Literal["train", "val", "test"]], optional): Live splits to clone; defaults to all
            version (int, optional): Saved version to clone instead of live images
            image_ids (Sequence[str], optional): Clone only these live images
            annotations (bool, optional): Copy annotations with the images; false clones raw images only
            into (str, optional): Merge unlabeled into this dataset you own instead
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsCloneResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsCloneResponse,
            self._client.request(
                "POST",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/clone",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={
                    "name": name,
                    "dataset": dataset_body,
                    "description": description,
                    "visibility": visibility,
                    "license": license,
                    "owner": owner_body,
                    "splits": splits,
                    "version": version,
                    "imageIds": image_ids,
                    "annotations": annotations,
                    "into": into,
                },
            ),
        )

    def retrieve(
        self,
        owner: str,
        dataset: str,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsRetrieveResponse:
        """Get a dataset.

        Returns a dataset by owner and dataset name. A clone includes its immediate source path when you can view the source.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsRetrieveResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsRetrieveResponse,
            self._client.request(
                "GET",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
            ),
        )

    def update(
        self,
        owner: str,
        dataset: str,
        *,
        starred: bool | NotGiven = NOT_GIVEN,
        name: str | NotGiven = NOT_GIVEN,
        description: str | NotGiven = NOT_GIVEN,
        metadata: dict[str, Any] | NotGiven = NOT_GIVEN,
        visibility: Literal["public", "private"] | NotGiven = NOT_GIVEN,
        tags: Sequence[str] | NotGiven = NOT_GIVEN,
        class_names: Sequence[str] | NotGiven = NOT_GIVEN,
        initialize_class_names: bool | NotGiven = NOT_GIVEN,
        class_colors: dict[str, Any] | NotGiven = NOT_GIVEN,
        format: Literal["yolo", "coco", "raw", "ndjson"] | NotGiven = NOT_GIVEN,
        blur_faces: bool | NotGiven = NOT_GIVEN,
        task: Literal["detect", "segment", "semantic", "depth", "classify", "pose", "obb"] | NotGiven = NOT_GIVEN,
        kpt_skeleton_id: str | NotGiven = NOT_GIVEN,
        license: Literal[
            "None",
            "CC0-1.0",
            "PDM-1.0",
            "CC-BY-2.5",
            "CC-BY-3.0",
            "CC-BY-4.0",
            "CC-BY-NC-2.0",
            "CC-BY-NC-3.0",
            "CC-BY-NC-4.0",
            "CC-BY-SA-3.0",
            "CC-BY-SA-4.0",
            "CC-BY-NC-SA-3.0",
            "CC-BY-NC-SA-4.0",
            "CC-BY-ND-4.0",
            "CC-BY-NC-ND-2.0",
            "CC-BY-NC-ND-4.0",
            "Apache-2.0",
            "MIT",
            "BSD-3-Clause",
            "AGPL-3.0",
            "GPL-2.0",
            "GPL-3.0",
            "LGPL-3.0",
            "ODbL-1.0",
            "DbCL-1.0",
            "Research-Only",
            "Other",
        ]
        | NotGiven = NOT_GIVEN,
        icon_color: str | NotGiven = NOT_GIVEN,
        icon_letter: str | Literal[""] | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsUpdateResponse:
        """Update a dataset.

        Updates dataset properties. Changing the display name also changes the dataset name used in URLs.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            starred (bool, optional): starred request value.
            name (str, optional): name request value.
            description (str, optional): description request value.
            metadata (dict[str, Any], optional): Custom JSON metadata with keys limited to 128 characters and at most 500,000 serialized characters.
            visibility (Literal["public", "private"], optional): Resource visibility
            tags (Sequence[str], optional): tags request value.
            class_names (Sequence[str], optional): classNames request value.
            initialize_class_names (bool, optional): Require the dataset to have no classes or annotations
            class_colors (dict[str, Any], optional): classColors request value.
            format (Literal["yolo", "coco", "raw", "ndjson"], optional): Dataset annotation format
            blur_faces (bool, optional): blurFaces request value.
            task (Literal["detect", "segment", "semantic", "depth", "classify", "pose", "obb"], optional): Dataset task type
            kpt_skeleton_id (str, optional): kptSkeletonId request value.
            license (Literal["None", "CC0-1.0", "PDM-1.0", "CC-BY-2.5", "CC-BY-3.0", "CC-BY-4.0", "CC-BY-NC-2.0", "CC-BY-NC-3.0", "CC-BY-NC-4.0", "CC-BY-SA-3.0", "CC-BY-SA-4.0", "CC-BY-NC-SA-3.0", "CC-BY-NC-SA-4.0", "CC-BY-ND-4.0", "CC-BY-NC-ND-2.0", "CC-BY-NC-ND-4.0", "Apache-2.0", "MIT", "BSD-3-Clause", "AGPL-3.0", "GPL-2.0", "GPL-3.0", "LGPL-3.0", "ODbL-1.0", "DbCL-1.0", "Research-Only", "Other"], optional): Dataset license identifier
            icon_color (str, optional): iconColor request value.
            icon_letter (str | Literal[""], optional): iconLetter request value.
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsUpdateResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsUpdateResponse,
            self._client.request(
                "PATCH",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={
                    "starred": starred,
                    "name": name,
                    "description": description,
                    "metadata": metadata,
                    "visibility": visibility,
                    "tags": tags,
                    "classNames": class_names,
                    "initializeClassNames": initialize_class_names,
                    "classColors": class_colors,
                    "format": format,
                    "blurFaces": blur_faces,
                    "task": task,
                    "kptSkeletonId": kpt_skeleton_id,
                    "license": license,
                    "iconColor": icon_color,
                    "iconLetter": icon_letter,
                },
            ),
        )

    def delete(
        self,
        owner: str,
        dataset: str,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsDeleteResponse:
        """Delete a dataset.

        Moves a dataset to trash for 30 days.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsDeleteResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsDeleteResponse,
            self._client.request(
                "DELETE",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
            ),
        )

    def embeddings(
        self,
        owner: str,
        dataset: str,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsEmbeddingsResponse:
        """Get dataset analysis status.

        Returns embedding analysis status, progress, and freshness.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsEmbeddingsResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsEmbeddingsResponse,
            self._client.request(
                "GET",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/embeddings",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
            ),
        )

    def create_embeddings(
        self,
        owner: str,
        dataset: str,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsCreateEmbeddingsResponse:
        """Analyze dataset embeddings.

        Starts embedding extraction and clustering.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsCreateEmbeddingsResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsCreateEmbeddingsResponse,
            self._client.request(
                "POST",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/embeddings",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
            ),
        )

    def delete_embeddings(
        self,
        owner: str,
        dataset: str,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsDeleteEmbeddingsResponse:
        """Cancel dataset analysis.

        Cancels the active embedding analysis job, if present.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsDeleteEmbeddingsResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsDeleteEmbeddingsResponse,
            self._client.request(
                "DELETE",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/embeddings",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
            ),
        )

    def export(
        self,
        owner: str,
        dataset: str,
        *,
        v: int | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsExportResponse:
        """Download a dataset export.

        Returns a signed URL for the current dataset or a saved version snapshot.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            v (int, optional): Saved version number
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsExportResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsExportResponse,
            self._client.request(
                "GET",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/export",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                params=[*_query_parameter("v", v, style="form", explode=True)],
            ),
        )

    def create_export(
        self,
        owner: str,
        dataset: str,
        *,
        description: str | NotGiven = NOT_GIVEN,
        download: bool | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsCreateExportResponse:
        """Create a dataset version.

        Creates an immutable numbered snapshot and returns its signed NDJSON download URL.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            description (str, optional): description request value.
            download (bool, optional): Return a signed NDJSON download URL; false saves the version without preparing a download
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsCreateExportResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsCreateExportResponse,
            self._client.request(
                "POST",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/export",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"description": description, "download": download},
            ),
        )

    def update_export(
        self,
        owner: str,
        dataset: str,
        *,
        version: int,
        description: str,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsUpdateExportResponse:
        """Update a dataset version description.

        Updates the description stored on an existing saved dataset version.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            version (int): version request value.
            description (str): description request value.
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsUpdateExportResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsUpdateExportResponse,
            self._client.request(
                "PATCH",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/export",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"version": version, "description": description},
            ),
        )

    def adopt_images(
        self,
        owner: str,
        dataset: str,
        *,
        image_ids: Sequence[str] | NotGiven = NOT_GIVEN,
        where: dict[str, Any] | NotGiven = NOT_GIVEN,
        release: bool | NotGiven = NOT_GIVEN,
        class_mapping: dict[str, Any] | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsAdoptImagesResponse:
        """Copy or move images to a dataset.

        Copies hosted images as content-addressed references without moving bytes. Omit release and classMapping for unlabeled train images. Set release to false (copy) or true (move), or supply classMapping, to preserve annotations, metadata, depth targets, and splits from editable sources; classes match by name. Other readable sources remain unlabeled train images. Moves delete only inserted source rows in the same transaction. Existing images are skipped. With where, continue with where.cursor set to nextCursor until absent.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            image_ids (Sequence[str], optional): imageIds request value.
            where (dict[str, Any], optional): Instead of imageIds, use {"owner":"OWNER","dataset":"SOURCE","labels":"all|labeled|unlabeled"} to match live, error-free images. Optional split and classId. Ordered batches use ascending image IDs with optional cursor and limit (max 1000). Requires editor access.
            release (bool, optional): Set false to copy editable-source annotations, metadata, depth targets, and splits; true also deletes source rows atomically. Omit both release and classMapping to adopt unlabeled train images.
            class_mapping (dict[str, Any], optional): Mapping from source class names to this dataset
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsAdoptImagesResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsAdoptImagesResponse,
            self._client.request(
                "POST",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/images/adopt",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"imageIds": image_ids, "where": where, "release": release, "classMapping": class_mapping},
            ),
        )

    def clustering(
        self,
        owner: str,
        dataset: str,
        *,
        offset: int | NotGiven = NOT_GIVEN,
        limit: int | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsClusteringResponse:
        """Get dataset clustering layout.

        Returns paginated image coordinates from a completed dataset analysis.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            offset (int, optional): offset query parameter.
            limit (int, optional): Maximum points to return
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsClusteringResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsClusteringResponse,
            self._client.request(
                "GET",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/images/clustering",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                params=[
                    *_query_parameter("offset", offset, style="form", explode=True),
                    *_query_parameter("limit", limit, style="form", explode=True),
                ],
            ),
        )

    def images(
        self,
        owner: str,
        dataset: str,
        *,
        limit: int | NotGiven = NOT_GIVEN,
        offset: int | NotGiven = NOT_GIVEN,
        cursor: str | NotGiven = NOT_GIVEN,
        include_total: Literal["true", "false"] | NotGiven = NOT_GIVEN,
        split: Literal["train", "val", "test"] | NotGiven = NOT_GIVEN,
        has_error: Literal["true", "false"] | NotGiven = NOT_GIVEN,
        has_label: Literal["true", "false"] | NotGiven = NOT_GIVEN,
        class_ids: str | NotGiven = NOT_GIVEN,
        search: str | NotGiven = NOT_GIVEN,
        q: str | NotGiven = NOT_GIVEN,
        sort: Literal[
            "newest",
            "oldest",
            "name-asc",
            "name-desc",
            "height-asc",
            "height-desc",
            "width-asc",
            "width-desc",
            "size-asc",
            "size-desc",
            "labels-desc",
            "labels-asc",
            "random",
        ]
        | NotGiven = NOT_GIVEN,
        include_thumbnails: Literal["true", "false"] | NotGiven = NOT_GIVEN,
        include_image_urls: Literal["true", "false"] | NotGiven = NOT_GIVEN,
        include_labels: Literal["true", "false"] | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsImagesResponse:
        """List dataset images.

        Returns paginated images. Capped preview annotations are included only when requested. `search` matches names, classes and metadata. `q` is a hybrid search, ordered by relevance instead of `sort`: every image whose name, class or metadata matches it, best visual match first, then the best 1,000 visual matches among the rest.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            limit (int, optional): Maximum images to return
            offset (int, optional): Images to skip
            cursor (str, optional): Last image ID from the previous page
            include_total (Literal["true", "false"], optional): Include the total matching image count
            split (Literal["train", "val", "test"], optional): Dataset split
            has_error (Literal["true", "false"], optional): Filter by processing error state
            has_label (Literal["true", "false"], optional): Filter by annotation state
            class_ids (str, optional): Comma-separated class IDs; empty matches no images
            search (str, optional): Image name, class name or metadata search
            q (str, optional): Hybrid search: name, class and metadata matches, then images that look like it, by relevance
            sort (Literal["newest", "oldest", "name-asc", "name-desc", "height-asc", "height-desc", "width-asc", "width-desc", "size-asc", "size-desc", "labels-desc", "labels-asc", "random"], optional): Sort order; `random` is a stable shuffle
            include_thumbnails (Literal["true", "false"], optional): Include signed thumbnail URLs
            include_image_urls (Literal["true", "false"], optional): Include signed full-size image URLs
            include_labels (Literal["true", "false"], optional): Include capped preview annotations
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsImagesResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsImagesResponse,
            self._client.request(
                "GET",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/images",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                params=[
                    *_query_parameter("limit", limit, style="form", explode=True),
                    *_query_parameter("offset", offset, style="form", explode=True),
                    *_query_parameter("cursor", cursor, style="form", explode=True),
                    *_query_parameter("includeTotal", include_total, style="form", explode=True),
                    *_query_parameter("split", split, style="form", explode=True),
                    *_query_parameter("hasError", has_error, style="form", explode=True),
                    *_query_parameter("hasLabel", has_label, style="form", explode=True),
                    *_query_parameter("classIds", class_ids, style="form", explode=True),
                    *_query_parameter("search", search, style="form", explode=True),
                    *_query_parameter("q", q, style="form", explode=True),
                    *_query_parameter("sort", sort, style="form", explode=True),
                    *_query_parameter("includeThumbnails", include_thumbnails, style="form", explode=True),
                    *_query_parameter("includeImageUrls", include_image_urls, style="form", explode=True),
                    *_query_parameter("includeLabels", include_labels, style="form", explode=True),
                ],
            ),
        )

    def selected_images(
        self,
        owner: str,
        dataset: str,
        *,
        image_ids: Sequence[str],
        split: Literal["train", "val", "test"] | NotGiven = NOT_GIVEN,
        has_error: Literal["true", "false"] | NotGiven = NOT_GIVEN,
        has_label: Literal["true", "false"] | NotGiven = NOT_GIVEN,
        class_ids: str | NotGiven = NOT_GIVEN,
        search: str | NotGiven = NOT_GIVEN,
        q: str | NotGiven = NOT_GIVEN,
        sort: Literal[
            "newest",
            "oldest",
            "name-asc",
            "name-desc",
            "height-asc",
            "height-desc",
            "width-asc",
            "width-desc",
            "size-asc",
            "size-desc",
            "labels-desc",
            "labels-asc",
            "random",
        ]
        | NotGiven = NOT_GIVEN,
        include_thumbnails: Literal["true", "false"] | NotGiven = NOT_GIVEN,
        include_image_urls: Literal["true", "false"] | NotGiven = NOT_GIVEN,
        include_labels: Literal["true", "false"] | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsSelectedImagesResponse:
        """Get selected dataset images.

        Returns the requested images with optional signed URLs and capped preview annotations. A `q` keeps only its hybrid matches, best first.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            split (Literal["train", "val", "test"], optional): Dataset split
            has_error (Literal["true", "false"], optional): Filter by processing error state
            has_label (Literal["true", "false"], optional): Filter by annotation state
            class_ids (str, optional): Comma-separated class IDs; empty matches no images
            search (str, optional): Image name, class name or metadata search
            q (str, optional): Hybrid search: name, class and metadata matches, then images that look like it, by relevance
            sort (Literal["newest", "oldest", "name-asc", "name-desc", "height-asc", "height-desc", "width-asc", "width-desc", "size-asc", "size-desc", "labels-desc", "labels-asc", "random"], optional): Sort order; `random` is a stable shuffle
            include_thumbnails (Literal["true", "false"], optional): Include signed thumbnail URLs
            include_image_urls (Literal["true", "false"], optional): Include signed full-size image URLs
            include_labels (Literal["true", "false"], optional): Include capped preview annotations
            image_ids (Sequence[str]): imageIds request value.
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsSelectedImagesResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsSelectedImagesResponse,
            self._client.request(
                "POST",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/images",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                params=[
                    *_query_parameter("split", split, style="form", explode=True),
                    *_query_parameter("hasError", has_error, style="form", explode=True),
                    *_query_parameter("hasLabel", has_label, style="form", explode=True),
                    *_query_parameter("classIds", class_ids, style="form", explode=True),
                    *_query_parameter("search", search, style="form", explode=True),
                    *_query_parameter("q", q, style="form", explode=True),
                    *_query_parameter("sort", sort, style="form", explode=True),
                    *_query_parameter("includeThumbnails", include_thumbnails, style="form", explode=True),
                    *_query_parameter("includeImageUrls", include_image_urls, style="form", explode=True),
                    *_query_parameter("includeLabels", include_labels, style="form", explode=True),
                ],
                json={"imageIds": image_ids},
            ),
        )

    def ingest(
        self,
        owner: str,
        dataset: str,
        *,
        body: dict[str, Any],
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsIngestResponse:
        """Import data into a dataset.

        Verifies and completes an upload before processing it, or imports a remote archive or connected data source into this dataset. Calling upload/complete first is optional for dataset uploads.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            body (dict[str, Any]): Input for dataset ingest job
                Valid body objects (? marks an optional key): {targetSplit?: "train"|"val"|"test", conflictPolicy?: "skip"|"keep_both"|"replace", sessionId, classMapping?, imageMetadata?, generated?} or {targetSplit?: "train"|"val"|"test", conflictPolicy?: "skip"|"keep_both"|"replace", sourceUrl, imageMetadata?} or {targetSplit?: "train"|"val"|"test", conflictPolicy?: "skip"|"keep_both"|"replace", reference} or {targetSplit?: "train"|"val"|"test", conflictPolicy?: "skip"|"keep_both"|"replace"}
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsIngestResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsIngestResponse,
            self._client.request(
                "POST",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/ingest",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json=body,
            ),
        )

    def models(
        self,
        owner: str,
        dataset: str,
        *,
        offset: int | NotGiven = NOT_GIVEN,
        limit: int | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsModelsResponse:
        """List models trained on a dataset.

        Returns the newest accessible models whose training data references this dataset, with the count of all.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            offset (int, optional): Models to skip
            limit (int, optional): Maximum models to return
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsModelsResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsModelsResponse,
            self._client.request(
                "GET",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/models",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                params=[
                    *_query_parameter("offset", offset, style="form", explode=True),
                    *_query_parameter("limit", limit, style="form", explode=True),
                ],
            ),
        )

    def batch(
        self,
        owner: str,
        dataset: str,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsBatchResponse:
        """Get image-processing run status.

        Returns the dataset's in-flight image-processing run and its progress, or the last finished run awaiting dismissal. Results include partialImages when predictions reached the output limit and only complete boxes were recovered. For blur runs, activeJob.previews provides refreshed signed URLs for each prepared image and its thumbnail as it becomes ready.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsBatchResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsBatchResponse,
            self._client.request(
                "GET",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/predict/batch",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
            ),
        )

    def create_batch(
        self,
        owner: str,
        dataset: str,
        *,
        body: dict[str, Any],
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsCreateBatchResponse:
        """Auto-annotate images or blur faces.

        For auto-annotation, set `captureDatasetVersion: true` to save a Platform-hosted dataset version before the run. By default, the run starts without a version. It labels the dataset's unlabeled images with the given model, or every image when `includeAnnotated` is set; `maxImages` limits the run to its oldest N target images. With `yoloe26x`, `visualPrompts` drawn on `referenceImageId` are encoded once and find similar objects in every image, on detect, segment and OBB datasets. Set `operation: blur` to blur faces using the platform detector, optionally limited to `imageId`. Blurring requires hosted storage and creates no version. `confidence` defaults to 0.25; `boxScale` defaults to 1 and scales face boxes around their centers. Set `preview: true` to prepare up to six full-resolution images and their thumbnails without changing the dataset. Pass the returned `jobId` as `previewJobId` with the same settings to apply those exact assets; only remaining dataset images require processing. Existing labels are never changed, and the run is billed for the images it actually processes.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            body (dict[str, Any]): Auto-annotate images or preview and apply face blurring
                Valid body objects (? marks an optional key): {modelId, visualPrompts?, referenceImageId?, confidence?, iou?, classMapping?, operation?: "annotate", captureDatasetVersion?, includeAnnotated?, maxImages?} or {operation: "blur", confidence?, boxScale?, preview?, imageId?, previewJobId?}
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsCreateBatchResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsCreateBatchResponse,
            self._client.request(
                "POST",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/predict/batch",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json=body,
            ),
        )

    def delete_batch(
        self,
        owner: str,
        dataset: str,
        *,
        preview_job_id: str | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsDeleteBatchResponse:
        """Cancel or dismiss an image-processing run.

        Omit previewJobId to cancel the dataset's active run or dismiss its finished summary and settle billing. Returns none if no action was taken.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            preview_job_id (str, optional): Only target this face-blur preview. Omit for a regular run.
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsDeleteBatchResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsDeleteBatchResponse,
            self._client.request(
                "DELETE",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/predict/batch",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                params=[*_query_parameter("previewJobId", preview_job_id, style="form", explode=True)],
            ),
        )

    def restore(
        self,
        owner: str,
        dataset: str,
        *,
        version: int,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsRestoreResponse:
        """Restore a dataset version.

        Restores dataset files, labels, and metadata from a previously saved version.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            version (int): version request value.
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsRestoreResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsRestoreResponse,
            self._client.request(
                "POST",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/restore",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"version": version},
            ),
        )

    def redistribute_splits(
        self,
        owner: str,
        dataset: str,
        *,
        train: int,
        val: int,
        test: int,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsRedistributeSplitsResponse:
        """Redistribute dataset splits.

        Randomly reassigns images using train, validation, and test percentages that total 100.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            train (int): Train split percentage
            val (int): Validation split percentage
            test (int): Test split percentage
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsRedistributeSplitsResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsRedistributeSplitsResponse,
            self._client.request(
                "POST",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/splits/redistribute",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"train": train, "val": val, "test": test},
            ),
        )

    def compare(
        self,
        owner: str,
        dataset: str,
        *,
        base: int,
        head: int,
        cursor: str | NotGiven = NOT_GIVEN,
        hash: str | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsCompareResponse:
        """Compare dataset versions.

        Lists images added, removed, modified, or moved between two saved versions with an exact summary and a preview of the first changed image on the first page, or returns one image as each version stores it.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            base (int): Version compared from
            head (int): Version compared to
            cursor (str, optional): Resume after a previous page's nextCursor
            hash (str, optional): Return this image as each version stores it instead of the change list
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsCompareResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsCompareResponse,
            self._client.request(
                "GET",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/versions/compare",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                params=[
                    *_query_parameter("base", base, style="form", explode=True),
                    *_query_parameter("head", head, style="form", explode=True),
                    *_query_parameter("cursor", cursor, style="form", explode=True),
                    *_query_parameter("hash", hash, style="form", explode=True),
                ],
            ),
        )

    def list(
        self,
        owner: str,
        *,
        limit: int | NotGiven = NOT_GIVEN,
        include_samples: Literal["true", "false"] | NotGiven = NOT_GIVEN,
        include_image_urls: Literal["true", "false"] | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsListResponse:
        """List datasets.

        Returns datasets owned by the named owner. Private datasets require workspace access.

        Args:
            owner (str): Dataset owner
            limit (int, optional): Maximum datasets to return
            include_samples (Literal["true", "false"], optional): Include sample image previews
            include_image_urls (Literal["true", "false"], optional): Include full-size sample image fallback URLs
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsListResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsListResponse,
            self._client.request(
                "GET",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                params=[
                    *_query_parameter("limit", limit, style="form", explode=True),
                    *_query_parameter("includeSamples", include_samples, style="form", explode=True),
                    *_query_parameter("includeImageUrls", include_image_urls, style="form", explode=True),
                ],
            ),
        )

    def create(
        self,
        *,
        dataset: str,
        name: str,
        description: str | NotGiven = NOT_GIVEN,
        metadata: dict[str, Any] | NotGiven = NOT_GIVEN,
        visibility: Literal["public", "private"] | NotGiven = NOT_GIVEN,
        blur_faces: bool | NotGiven = NOT_GIVEN,
        task: Literal["detect", "segment", "semantic", "depth", "classify", "pose", "obb"] | NotGiven = NOT_GIVEN,
        image_count: int | NotGiven = NOT_GIVEN,
        class_names: Sequence[str] | NotGiven = NOT_GIVEN,
        format: Literal["yolo", "coco", "raw", "ndjson"] | NotGiven = NOT_GIVEN,
        tags: Sequence[str] | NotGiven = NOT_GIVEN,
        license: Literal[
            "None",
            "CC0-1.0",
            "PDM-1.0",
            "CC-BY-2.5",
            "CC-BY-3.0",
            "CC-BY-4.0",
            "CC-BY-NC-2.0",
            "CC-BY-NC-3.0",
            "CC-BY-NC-4.0",
            "CC-BY-SA-3.0",
            "CC-BY-SA-4.0",
            "CC-BY-NC-SA-3.0",
            "CC-BY-NC-SA-4.0",
            "CC-BY-ND-4.0",
            "CC-BY-NC-ND-2.0",
            "CC-BY-NC-ND-4.0",
            "Apache-2.0",
            "MIT",
            "BSD-3-Clause",
            "AGPL-3.0",
            "GPL-2.0",
            "GPL-3.0",
            "LGPL-3.0",
            "ODbL-1.0",
            "DbCL-1.0",
            "Research-Only",
            "Other",
        ]
        | NotGiven = NOT_GIVEN,
        owner: str | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsCreateResponse:
        """Create a dataset.

        Creates an empty dataset in your personal workspace or a team workspace. An existing slug is rejected with 409.

        Args:
            dataset (str): Dataset name used in Platform URLs
            name (str): Display name
            description (str, optional): description request value.
            metadata (dict[str, Any], optional): Custom JSON metadata with keys limited to 128 characters and at most 500,000 serialized characters.
            visibility (Literal["public", "private"], optional): Resource visibility
            blur_faces (bool, optional): Automatically blur faces in uploaded images
            task (Literal["detect", "segment", "semantic", "depth", "classify", "pose", "obb"], optional): Dataset task type
            image_count (int, optional): imageCount request value.
            class_names (Sequence[str], optional): classNames request value.
            format (Literal["yolo", "coco", "raw", "ndjson"], optional): Dataset annotation format
            tags (Sequence[str], optional): tags request value.
            license (Literal["None", "CC0-1.0", "PDM-1.0", "CC-BY-2.5", "CC-BY-3.0", "CC-BY-4.0", "CC-BY-NC-2.0", "CC-BY-NC-3.0", "CC-BY-NC-4.0", "CC-BY-SA-3.0", "CC-BY-SA-4.0", "CC-BY-NC-SA-3.0", "CC-BY-NC-SA-4.0", "CC-BY-ND-4.0", "CC-BY-NC-ND-2.0", "CC-BY-NC-ND-4.0", "Apache-2.0", "MIT", "BSD-3-Clause", "AGPL-3.0", "GPL-2.0", "GPL-3.0", "LGPL-3.0", "ODbL-1.0", "DbCL-1.0", "Research-Only", "Other"], optional): Dataset license identifier
            owner (str, optional): Workspace owner
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsCreateResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsCreateResponse,
            self._client.request(
                "POST",
                "/v1/datasets",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={
                    "dataset": dataset,
                    "name": name,
                    "description": description,
                    "metadata": metadata,
                    "visibility": visibility,
                    "blurFaces": blur_faces,
                    "task": task,
                    "imageCount": image_count,
                    "classNames": class_names,
                    "format": format,
                    "tags": tags,
                    "license": license,
                    "owner": owner,
                },
            ),
        )

    def import_cvat(
        self,
        *,
        project_ids: Sequence[str],
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsImportCvatResponse:
        """Import projects and tasks from CVAT.

        Imports selected projects and standalone tasks from the connected CVAT account into the API key's workspace.

        Args:
            project_ids (Sequence[str]): projectIds request value.
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsImportCvatResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsImportCvatResponse,
            self._client.request(
                "POST",
                "/v1/integrations/cvat/import",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"projectIds": project_ids},
            ),
        )

    def preview_cvat(
        self,
        *,
        api_key: str | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsPreviewCvatResponse:
        """Preview a CVAT import.

        Lists importable projects and standalone tasks with each one's forecast task, for the CVAT account saved in Settings → API Keys.

        Args:
            api_key (str, optional): CVAT access token
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsPreviewCvatResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsPreviewCvatResponse,
            self._client.request(
                "POST",
                "/v1/integrations/cvat/preview",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"apiKey": api_key},
            ),
        )

    def import_label_studio(
        self,
        *,
        project_ids: Sequence[int],
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsImportLabelStudioResponse:
        """Import projects from Label Studio.

        Imports selected projects from the connected Label Studio account into the API key's workspace.

        Args:
            project_ids (Sequence[int]): projectIds request value.
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsImportLabelStudioResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsImportLabelStudioResponse,
            self._client.request(
                "POST",
                "/v1/integrations/label-studio/import",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"projectIds": project_ids},
            ),
        )

    def preview_label_studio(
        self,
        *,
        api_key: str | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsPreviewLabelStudioResponse:
        """Preview a Label Studio import.

        Lists importable projects with each project's forecast task, for the Label Studio account saved in Settings → API Keys.

        Args:
            api_key (str, optional): Label Studio access token
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsPreviewLabelStudioResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsPreviewLabelStudioResponse,
            self._client.request(
                "POST",
                "/v1/integrations/label-studio/preview",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"apiKey": api_key},
            ),
        )

    def import_roboflow(
        self,
        *,
        items: Sequence[dict[str, Any]],
        api_key: str | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsImportRoboflowResponse:
        """Import datasets from Roboflow.

        Imports selected Roboflow dataset versions into the API key's workspace.

        Args:
            api_key (str, optional): Roboflow API key
            items (Sequence[dict[str, Any]]): items request value.
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsImportRoboflowResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsImportRoboflowResponse,
            self._client.request(
                "POST",
                "/v1/integrations/roboflow/import",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"apiKey": api_key, "items": items},
            ),
        )

    def preview_roboflow(
        self,
        *,
        api_key: str | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsPreviewRoboflowResponse:
        """Preview a Roboflow import.

        Lists the datasets available for import with the Roboflow API key saved in Settings → API Keys.

        Args:
            api_key (str, optional): Roboflow API key
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsPreviewRoboflowResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsPreviewRoboflowResponse,
            self._client.request(
                "POST",
                "/v1/integrations/roboflow/preview",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"apiKey": api_key},
            ),
        )


class AsyncDatasets:
    """Asynchronous Datasets API operations."""

    def __init__(self, client: AsyncAPIClient) -> None:
        self._client = client

    async def class_stats(
        self,
        owner: str,
        dataset: str,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsClassStatsResponse:
        """Get dataset statistics.

        Returns class counts, image distributions, and annotation heatmaps.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsClassStatsResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsClassStatsResponse,
            await self._client.request(
                "GET",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/class-stats",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
            ),
        )

    async def delete_classes(
        self,
        owner: str,
        dataset: str,
        *,
        class_ids: Sequence[int],
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsDeleteClassesResponse:
        """Delete dataset classes.

        Deletes annotations in the selected classes, removes the classes, and shifts remaining class IDs.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            class_ids (Sequence[int]): classIds request value.
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsDeleteClassesResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsDeleteClassesResponse,
            await self._client.request(
                "POST",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/classes/delete",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"classIds": class_ids},
            ),
        )

    async def merge_classes(
        self,
        owner: str,
        dataset: str,
        *,
        source_class_ids: Sequence[int],
        target_class_id: int,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsMergeClassesResponse:
        """Merge dataset classes.

        Reassigns annotations to one target class and removes the source classes.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            source_class_ids (Sequence[int]): sourceClassIds request value.
            target_class_id (int): targetClassId request value.
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsMergeClassesResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsMergeClassesResponse,
            await self._client.request(
                "POST",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/classes/merge",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"sourceClassIds": source_class_ids, "targetClassId": target_class_id},
            ),
        )

    async def clone(
        self,
        owner: str,
        dataset: str,
        *,
        name: str | NotGiven = NOT_GIVEN,
        dataset_body: str | NotGiven = NOT_GIVEN,
        description: str | NotGiven = NOT_GIVEN,
        visibility: Literal["public", "private"] | NotGiven = NOT_GIVEN,
        license: Literal[
            "None",
            "CC0-1.0",
            "PDM-1.0",
            "CC-BY-2.5",
            "CC-BY-3.0",
            "CC-BY-4.0",
            "CC-BY-NC-2.0",
            "CC-BY-NC-3.0",
            "CC-BY-NC-4.0",
            "CC-BY-SA-3.0",
            "CC-BY-SA-4.0",
            "CC-BY-NC-SA-3.0",
            "CC-BY-NC-SA-4.0",
            "CC-BY-ND-4.0",
            "CC-BY-NC-ND-2.0",
            "CC-BY-NC-ND-4.0",
            "Apache-2.0",
            "MIT",
            "BSD-3-Clause",
            "AGPL-3.0",
            "GPL-2.0",
            "GPL-3.0",
            "LGPL-3.0",
            "ODbL-1.0",
            "DbCL-1.0",
            "Research-Only",
            "Other",
        ]
        | NotGiven = NOT_GIVEN,
        owner_body: str | NotGiven = NOT_GIVEN,
        splits: Sequence[Literal["train", "val", "test"]] | NotGiven = NOT_GIVEN,
        version: int | NotGiven = NOT_GIVEN,
        image_ids: Sequence[str] | NotGiven = NOT_GIVEN,
        annotations: bool | NotGiven = NOT_GIVEN,
        into: str | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsCloneResponse:
        """Clone a dataset.

        Copies an accessible dataset, or selected splits, a saved version, or selected images of it, into your workspace or into a dataset you own.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            name (str, optional): name request value.
            dataset_body (str, optional): Name for the cloned dataset
            description (str, optional): description request value.
            visibility (Literal["public", "private"], optional): Resource visibility
            license (Literal["None", "CC0-1.0", "PDM-1.0", "CC-BY-2.5", "CC-BY-3.0", "CC-BY-4.0", "CC-BY-NC-2.0", "CC-BY-NC-3.0", "CC-BY-NC-4.0", "CC-BY-SA-3.0", "CC-BY-SA-4.0", "CC-BY-NC-SA-3.0", "CC-BY-NC-SA-4.0", "CC-BY-ND-4.0", "CC-BY-NC-ND-2.0", "CC-BY-NC-ND-4.0", "Apache-2.0", "MIT", "BSD-3-Clause", "AGPL-3.0", "GPL-2.0", "GPL-3.0", "LGPL-3.0", "ODbL-1.0", "DbCL-1.0", "Research-Only", "Other"], optional): Dataset license identifier
            owner_body (str, optional): Destination owner
            splits (Sequence[Literal["train", "val", "test"]], optional): Live splits to clone; defaults to all
            version (int, optional): Saved version to clone instead of live images
            image_ids (Sequence[str], optional): Clone only these live images
            annotations (bool, optional): Copy annotations with the images; false clones raw images only
            into (str, optional): Merge unlabeled into this dataset you own instead
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsCloneResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsCloneResponse,
            await self._client.request(
                "POST",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/clone",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={
                    "name": name,
                    "dataset": dataset_body,
                    "description": description,
                    "visibility": visibility,
                    "license": license,
                    "owner": owner_body,
                    "splits": splits,
                    "version": version,
                    "imageIds": image_ids,
                    "annotations": annotations,
                    "into": into,
                },
            ),
        )

    async def retrieve(
        self,
        owner: str,
        dataset: str,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsRetrieveResponse:
        """Get a dataset.

        Returns a dataset by owner and dataset name. A clone includes its immediate source path when you can view the source.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsRetrieveResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsRetrieveResponse,
            await self._client.request(
                "GET",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
            ),
        )

    async def update(
        self,
        owner: str,
        dataset: str,
        *,
        starred: bool | NotGiven = NOT_GIVEN,
        name: str | NotGiven = NOT_GIVEN,
        description: str | NotGiven = NOT_GIVEN,
        metadata: dict[str, Any] | NotGiven = NOT_GIVEN,
        visibility: Literal["public", "private"] | NotGiven = NOT_GIVEN,
        tags: Sequence[str] | NotGiven = NOT_GIVEN,
        class_names: Sequence[str] | NotGiven = NOT_GIVEN,
        initialize_class_names: bool | NotGiven = NOT_GIVEN,
        class_colors: dict[str, Any] | NotGiven = NOT_GIVEN,
        format: Literal["yolo", "coco", "raw", "ndjson"] | NotGiven = NOT_GIVEN,
        blur_faces: bool | NotGiven = NOT_GIVEN,
        task: Literal["detect", "segment", "semantic", "depth", "classify", "pose", "obb"] | NotGiven = NOT_GIVEN,
        kpt_skeleton_id: str | NotGiven = NOT_GIVEN,
        license: Literal[
            "None",
            "CC0-1.0",
            "PDM-1.0",
            "CC-BY-2.5",
            "CC-BY-3.0",
            "CC-BY-4.0",
            "CC-BY-NC-2.0",
            "CC-BY-NC-3.0",
            "CC-BY-NC-4.0",
            "CC-BY-SA-3.0",
            "CC-BY-SA-4.0",
            "CC-BY-NC-SA-3.0",
            "CC-BY-NC-SA-4.0",
            "CC-BY-ND-4.0",
            "CC-BY-NC-ND-2.0",
            "CC-BY-NC-ND-4.0",
            "Apache-2.0",
            "MIT",
            "BSD-3-Clause",
            "AGPL-3.0",
            "GPL-2.0",
            "GPL-3.0",
            "LGPL-3.0",
            "ODbL-1.0",
            "DbCL-1.0",
            "Research-Only",
            "Other",
        ]
        | NotGiven = NOT_GIVEN,
        icon_color: str | NotGiven = NOT_GIVEN,
        icon_letter: str | Literal[""] | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsUpdateResponse:
        """Update a dataset.

        Updates dataset properties. Changing the display name also changes the dataset name used in URLs.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            starred (bool, optional): starred request value.
            name (str, optional): name request value.
            description (str, optional): description request value.
            metadata (dict[str, Any], optional): Custom JSON metadata with keys limited to 128 characters and at most 500,000 serialized characters.
            visibility (Literal["public", "private"], optional): Resource visibility
            tags (Sequence[str], optional): tags request value.
            class_names (Sequence[str], optional): classNames request value.
            initialize_class_names (bool, optional): Require the dataset to have no classes or annotations
            class_colors (dict[str, Any], optional): classColors request value.
            format (Literal["yolo", "coco", "raw", "ndjson"], optional): Dataset annotation format
            blur_faces (bool, optional): blurFaces request value.
            task (Literal["detect", "segment", "semantic", "depth", "classify", "pose", "obb"], optional): Dataset task type
            kpt_skeleton_id (str, optional): kptSkeletonId request value.
            license (Literal["None", "CC0-1.0", "PDM-1.0", "CC-BY-2.5", "CC-BY-3.0", "CC-BY-4.0", "CC-BY-NC-2.0", "CC-BY-NC-3.0", "CC-BY-NC-4.0", "CC-BY-SA-3.0", "CC-BY-SA-4.0", "CC-BY-NC-SA-3.0", "CC-BY-NC-SA-4.0", "CC-BY-ND-4.0", "CC-BY-NC-ND-2.0", "CC-BY-NC-ND-4.0", "Apache-2.0", "MIT", "BSD-3-Clause", "AGPL-3.0", "GPL-2.0", "GPL-3.0", "LGPL-3.0", "ODbL-1.0", "DbCL-1.0", "Research-Only", "Other"], optional): Dataset license identifier
            icon_color (str, optional): iconColor request value.
            icon_letter (str | Literal[""], optional): iconLetter request value.
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsUpdateResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsUpdateResponse,
            await self._client.request(
                "PATCH",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={
                    "starred": starred,
                    "name": name,
                    "description": description,
                    "metadata": metadata,
                    "visibility": visibility,
                    "tags": tags,
                    "classNames": class_names,
                    "initializeClassNames": initialize_class_names,
                    "classColors": class_colors,
                    "format": format,
                    "blurFaces": blur_faces,
                    "task": task,
                    "kptSkeletonId": kpt_skeleton_id,
                    "license": license,
                    "iconColor": icon_color,
                    "iconLetter": icon_letter,
                },
            ),
        )

    async def delete(
        self,
        owner: str,
        dataset: str,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsDeleteResponse:
        """Delete a dataset.

        Moves a dataset to trash for 30 days.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsDeleteResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsDeleteResponse,
            await self._client.request(
                "DELETE",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
            ),
        )

    async def embeddings(
        self,
        owner: str,
        dataset: str,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsEmbeddingsResponse:
        """Get dataset analysis status.

        Returns embedding analysis status, progress, and freshness.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsEmbeddingsResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsEmbeddingsResponse,
            await self._client.request(
                "GET",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/embeddings",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
            ),
        )

    async def create_embeddings(
        self,
        owner: str,
        dataset: str,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsCreateEmbeddingsResponse:
        """Analyze dataset embeddings.

        Starts embedding extraction and clustering.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsCreateEmbeddingsResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsCreateEmbeddingsResponse,
            await self._client.request(
                "POST",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/embeddings",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
            ),
        )

    async def delete_embeddings(
        self,
        owner: str,
        dataset: str,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsDeleteEmbeddingsResponse:
        """Cancel dataset analysis.

        Cancels the active embedding analysis job, if present.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsDeleteEmbeddingsResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsDeleteEmbeddingsResponse,
            await self._client.request(
                "DELETE",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/embeddings",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
            ),
        )

    async def export(
        self,
        owner: str,
        dataset: str,
        *,
        v: int | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsExportResponse:
        """Download a dataset export.

        Returns a signed URL for the current dataset or a saved version snapshot.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            v (int, optional): Saved version number
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsExportResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsExportResponse,
            await self._client.request(
                "GET",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/export",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                params=[*_query_parameter("v", v, style="form", explode=True)],
            ),
        )

    async def create_export(
        self,
        owner: str,
        dataset: str,
        *,
        description: str | NotGiven = NOT_GIVEN,
        download: bool | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsCreateExportResponse:
        """Create a dataset version.

        Creates an immutable numbered snapshot and returns its signed NDJSON download URL.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            description (str, optional): description request value.
            download (bool, optional): Return a signed NDJSON download URL; false saves the version without preparing a download
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsCreateExportResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsCreateExportResponse,
            await self._client.request(
                "POST",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/export",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"description": description, "download": download},
            ),
        )

    async def update_export(
        self,
        owner: str,
        dataset: str,
        *,
        version: int,
        description: str,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsUpdateExportResponse:
        """Update a dataset version description.

        Updates the description stored on an existing saved dataset version.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            version (int): version request value.
            description (str): description request value.
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsUpdateExportResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsUpdateExportResponse,
            await self._client.request(
                "PATCH",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/export",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"version": version, "description": description},
            ),
        )

    async def adopt_images(
        self,
        owner: str,
        dataset: str,
        *,
        image_ids: Sequence[str] | NotGiven = NOT_GIVEN,
        where: dict[str, Any] | NotGiven = NOT_GIVEN,
        release: bool | NotGiven = NOT_GIVEN,
        class_mapping: dict[str, Any] | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsAdoptImagesResponse:
        """Copy or move images to a dataset.

        Copies hosted images as content-addressed references without moving bytes. Omit release and classMapping for unlabeled train images. Set release to false (copy) or true (move), or supply classMapping, to preserve annotations, metadata, depth targets, and splits from editable sources; classes match by name. Other readable sources remain unlabeled train images. Moves delete only inserted source rows in the same transaction. Existing images are skipped. With where, continue with where.cursor set to nextCursor until absent.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            image_ids (Sequence[str], optional): imageIds request value.
            where (dict[str, Any], optional): Instead of imageIds, use {"owner":"OWNER","dataset":"SOURCE","labels":"all|labeled|unlabeled"} to match live, error-free images. Optional split and classId. Ordered batches use ascending image IDs with optional cursor and limit (max 1000). Requires editor access.
            release (bool, optional): Set false to copy editable-source annotations, metadata, depth targets, and splits; true also deletes source rows atomically. Omit both release and classMapping to adopt unlabeled train images.
            class_mapping (dict[str, Any], optional): Mapping from source class names to this dataset
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsAdoptImagesResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsAdoptImagesResponse,
            await self._client.request(
                "POST",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/images/adopt",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"imageIds": image_ids, "where": where, "release": release, "classMapping": class_mapping},
            ),
        )

    async def clustering(
        self,
        owner: str,
        dataset: str,
        *,
        offset: int | NotGiven = NOT_GIVEN,
        limit: int | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsClusteringResponse:
        """Get dataset clustering layout.

        Returns paginated image coordinates from a completed dataset analysis.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            offset (int, optional): offset query parameter.
            limit (int, optional): Maximum points to return
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsClusteringResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsClusteringResponse,
            await self._client.request(
                "GET",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/images/clustering",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                params=[
                    *_query_parameter("offset", offset, style="form", explode=True),
                    *_query_parameter("limit", limit, style="form", explode=True),
                ],
            ),
        )

    async def images(
        self,
        owner: str,
        dataset: str,
        *,
        limit: int | NotGiven = NOT_GIVEN,
        offset: int | NotGiven = NOT_GIVEN,
        cursor: str | NotGiven = NOT_GIVEN,
        include_total: Literal["true", "false"] | NotGiven = NOT_GIVEN,
        split: Literal["train", "val", "test"] | NotGiven = NOT_GIVEN,
        has_error: Literal["true", "false"] | NotGiven = NOT_GIVEN,
        has_label: Literal["true", "false"] | NotGiven = NOT_GIVEN,
        class_ids: str | NotGiven = NOT_GIVEN,
        search: str | NotGiven = NOT_GIVEN,
        q: str | NotGiven = NOT_GIVEN,
        sort: Literal[
            "newest",
            "oldest",
            "name-asc",
            "name-desc",
            "height-asc",
            "height-desc",
            "width-asc",
            "width-desc",
            "size-asc",
            "size-desc",
            "labels-desc",
            "labels-asc",
            "random",
        ]
        | NotGiven = NOT_GIVEN,
        include_thumbnails: Literal["true", "false"] | NotGiven = NOT_GIVEN,
        include_image_urls: Literal["true", "false"] | NotGiven = NOT_GIVEN,
        include_labels: Literal["true", "false"] | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsImagesResponse:
        """List dataset images.

        Returns paginated images. Capped preview annotations are included only when requested. `search` matches names, classes and metadata. `q` is a hybrid search, ordered by relevance instead of `sort`: every image whose name, class or metadata matches it, best visual match first, then the best 1,000 visual matches among the rest.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            limit (int, optional): Maximum images to return
            offset (int, optional): Images to skip
            cursor (str, optional): Last image ID from the previous page
            include_total (Literal["true", "false"], optional): Include the total matching image count
            split (Literal["train", "val", "test"], optional): Dataset split
            has_error (Literal["true", "false"], optional): Filter by processing error state
            has_label (Literal["true", "false"], optional): Filter by annotation state
            class_ids (str, optional): Comma-separated class IDs; empty matches no images
            search (str, optional): Image name, class name or metadata search
            q (str, optional): Hybrid search: name, class and metadata matches, then images that look like it, by relevance
            sort (Literal["newest", "oldest", "name-asc", "name-desc", "height-asc", "height-desc", "width-asc", "width-desc", "size-asc", "size-desc", "labels-desc", "labels-asc", "random"], optional): Sort order; `random` is a stable shuffle
            include_thumbnails (Literal["true", "false"], optional): Include signed thumbnail URLs
            include_image_urls (Literal["true", "false"], optional): Include signed full-size image URLs
            include_labels (Literal["true", "false"], optional): Include capped preview annotations
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsImagesResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsImagesResponse,
            await self._client.request(
                "GET",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/images",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                params=[
                    *_query_parameter("limit", limit, style="form", explode=True),
                    *_query_parameter("offset", offset, style="form", explode=True),
                    *_query_parameter("cursor", cursor, style="form", explode=True),
                    *_query_parameter("includeTotal", include_total, style="form", explode=True),
                    *_query_parameter("split", split, style="form", explode=True),
                    *_query_parameter("hasError", has_error, style="form", explode=True),
                    *_query_parameter("hasLabel", has_label, style="form", explode=True),
                    *_query_parameter("classIds", class_ids, style="form", explode=True),
                    *_query_parameter("search", search, style="form", explode=True),
                    *_query_parameter("q", q, style="form", explode=True),
                    *_query_parameter("sort", sort, style="form", explode=True),
                    *_query_parameter("includeThumbnails", include_thumbnails, style="form", explode=True),
                    *_query_parameter("includeImageUrls", include_image_urls, style="form", explode=True),
                    *_query_parameter("includeLabels", include_labels, style="form", explode=True),
                ],
            ),
        )

    async def selected_images(
        self,
        owner: str,
        dataset: str,
        *,
        image_ids: Sequence[str],
        split: Literal["train", "val", "test"] | NotGiven = NOT_GIVEN,
        has_error: Literal["true", "false"] | NotGiven = NOT_GIVEN,
        has_label: Literal["true", "false"] | NotGiven = NOT_GIVEN,
        class_ids: str | NotGiven = NOT_GIVEN,
        search: str | NotGiven = NOT_GIVEN,
        q: str | NotGiven = NOT_GIVEN,
        sort: Literal[
            "newest",
            "oldest",
            "name-asc",
            "name-desc",
            "height-asc",
            "height-desc",
            "width-asc",
            "width-desc",
            "size-asc",
            "size-desc",
            "labels-desc",
            "labels-asc",
            "random",
        ]
        | NotGiven = NOT_GIVEN,
        include_thumbnails: Literal["true", "false"] | NotGiven = NOT_GIVEN,
        include_image_urls: Literal["true", "false"] | NotGiven = NOT_GIVEN,
        include_labels: Literal["true", "false"] | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsSelectedImagesResponse:
        """Get selected dataset images.

        Returns the requested images with optional signed URLs and capped preview annotations. A `q` keeps only its hybrid matches, best first.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            split (Literal["train", "val", "test"], optional): Dataset split
            has_error (Literal["true", "false"], optional): Filter by processing error state
            has_label (Literal["true", "false"], optional): Filter by annotation state
            class_ids (str, optional): Comma-separated class IDs; empty matches no images
            search (str, optional): Image name, class name or metadata search
            q (str, optional): Hybrid search: name, class and metadata matches, then images that look like it, by relevance
            sort (Literal["newest", "oldest", "name-asc", "name-desc", "height-asc", "height-desc", "width-asc", "width-desc", "size-asc", "size-desc", "labels-desc", "labels-asc", "random"], optional): Sort order; `random` is a stable shuffle
            include_thumbnails (Literal["true", "false"], optional): Include signed thumbnail URLs
            include_image_urls (Literal["true", "false"], optional): Include signed full-size image URLs
            include_labels (Literal["true", "false"], optional): Include capped preview annotations
            image_ids (Sequence[str]): imageIds request value.
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsSelectedImagesResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsSelectedImagesResponse,
            await self._client.request(
                "POST",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/images",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                params=[
                    *_query_parameter("split", split, style="form", explode=True),
                    *_query_parameter("hasError", has_error, style="form", explode=True),
                    *_query_parameter("hasLabel", has_label, style="form", explode=True),
                    *_query_parameter("classIds", class_ids, style="form", explode=True),
                    *_query_parameter("search", search, style="form", explode=True),
                    *_query_parameter("q", q, style="form", explode=True),
                    *_query_parameter("sort", sort, style="form", explode=True),
                    *_query_parameter("includeThumbnails", include_thumbnails, style="form", explode=True),
                    *_query_parameter("includeImageUrls", include_image_urls, style="form", explode=True),
                    *_query_parameter("includeLabels", include_labels, style="form", explode=True),
                ],
                json={"imageIds": image_ids},
            ),
        )

    async def ingest(
        self,
        owner: str,
        dataset: str,
        *,
        body: dict[str, Any],
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsIngestResponse:
        """Import data into a dataset.

        Verifies and completes an upload before processing it, or imports a remote archive or connected data source into this dataset. Calling upload/complete first is optional for dataset uploads.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            body (dict[str, Any]): Input for dataset ingest job
                Valid body objects (? marks an optional key): {targetSplit?: "train"|"val"|"test", conflictPolicy?: "skip"|"keep_both"|"replace", sessionId, classMapping?, imageMetadata?, generated?} or {targetSplit?: "train"|"val"|"test", conflictPolicy?: "skip"|"keep_both"|"replace", sourceUrl, imageMetadata?} or {targetSplit?: "train"|"val"|"test", conflictPolicy?: "skip"|"keep_both"|"replace", reference} or {targetSplit?: "train"|"val"|"test", conflictPolicy?: "skip"|"keep_both"|"replace"}
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsIngestResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsIngestResponse,
            await self._client.request(
                "POST",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/ingest",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json=body,
            ),
        )

    async def models(
        self,
        owner: str,
        dataset: str,
        *,
        offset: int | NotGiven = NOT_GIVEN,
        limit: int | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsModelsResponse:
        """List models trained on a dataset.

        Returns the newest accessible models whose training data references this dataset, with the count of all.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            offset (int, optional): Models to skip
            limit (int, optional): Maximum models to return
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsModelsResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsModelsResponse,
            await self._client.request(
                "GET",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/models",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                params=[
                    *_query_parameter("offset", offset, style="form", explode=True),
                    *_query_parameter("limit", limit, style="form", explode=True),
                ],
            ),
        )

    async def batch(
        self,
        owner: str,
        dataset: str,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsBatchResponse:
        """Get image-processing run status.

        Returns the dataset's in-flight image-processing run and its progress, or the last finished run awaiting dismissal. Results include partialImages when predictions reached the output limit and only complete boxes were recovered. For blur runs, activeJob.previews provides refreshed signed URLs for each prepared image and its thumbnail as it becomes ready.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsBatchResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsBatchResponse,
            await self._client.request(
                "GET",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/predict/batch",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
            ),
        )

    async def create_batch(
        self,
        owner: str,
        dataset: str,
        *,
        body: dict[str, Any],
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsCreateBatchResponse:
        """Auto-annotate images or blur faces.

        For auto-annotation, set `captureDatasetVersion: true` to save a Platform-hosted dataset version before the run. By default, the run starts without a version. It labels the dataset's unlabeled images with the given model, or every image when `includeAnnotated` is set; `maxImages` limits the run to its oldest N target images. With `yoloe26x`, `visualPrompts` drawn on `referenceImageId` are encoded once and find similar objects in every image, on detect, segment and OBB datasets. Set `operation: blur` to blur faces using the platform detector, optionally limited to `imageId`. Blurring requires hosted storage and creates no version. `confidence` defaults to 0.25; `boxScale` defaults to 1 and scales face boxes around their centers. Set `preview: true` to prepare up to six full-resolution images and their thumbnails without changing the dataset. Pass the returned `jobId` as `previewJobId` with the same settings to apply those exact assets; only remaining dataset images require processing. Existing labels are never changed, and the run is billed for the images it actually processes.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            body (dict[str, Any]): Auto-annotate images or preview and apply face blurring
                Valid body objects (? marks an optional key): {modelId, visualPrompts?, referenceImageId?, confidence?, iou?, classMapping?, operation?: "annotate", captureDatasetVersion?, includeAnnotated?, maxImages?} or {operation: "blur", confidence?, boxScale?, preview?, imageId?, previewJobId?}
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsCreateBatchResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsCreateBatchResponse,
            await self._client.request(
                "POST",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/predict/batch",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json=body,
            ),
        )

    async def delete_batch(
        self,
        owner: str,
        dataset: str,
        *,
        preview_job_id: str | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsDeleteBatchResponse:
        """Cancel or dismiss an image-processing run.

        Omit previewJobId to cancel the dataset's active run or dismiss its finished summary and settle billing. Returns none if no action was taken.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            preview_job_id (str, optional): Only target this face-blur preview. Omit for a regular run.
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsDeleteBatchResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsDeleteBatchResponse,
            await self._client.request(
                "DELETE",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/predict/batch",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                params=[*_query_parameter("previewJobId", preview_job_id, style="form", explode=True)],
            ),
        )

    async def restore(
        self,
        owner: str,
        dataset: str,
        *,
        version: int,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsRestoreResponse:
        """Restore a dataset version.

        Restores dataset files, labels, and metadata from a previously saved version.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            version (int): version request value.
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsRestoreResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsRestoreResponse,
            await self._client.request(
                "POST",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/restore",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"version": version},
            ),
        )

    async def redistribute_splits(
        self,
        owner: str,
        dataset: str,
        *,
        train: int,
        val: int,
        test: int,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsRedistributeSplitsResponse:
        """Redistribute dataset splits.

        Randomly reassigns images using train, validation, and test percentages that total 100.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            train (int): Train split percentage
            val (int): Validation split percentage
            test (int): Test split percentage
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsRedistributeSplitsResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsRedistributeSplitsResponse,
            await self._client.request(
                "POST",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/splits/redistribute",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"train": train, "val": val, "test": test},
            ),
        )

    async def compare(
        self,
        owner: str,
        dataset: str,
        *,
        base: int,
        head: int,
        cursor: str | NotGiven = NOT_GIVEN,
        hash: str | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsCompareResponse:
        """Compare dataset versions.

        Lists images added, removed, modified, or moved between two saved versions with an exact summary and a preview of the first changed image on the first page, or returns one image as each version stores it.

        Args:
            owner (str): Dataset owner
            dataset (str): Dataset name
            base (int): Version compared from
            head (int): Version compared to
            cursor (str, optional): Resume after a previous page's nextCursor
            hash (str, optional): Return this image as each version stores it instead of the change list
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsCompareResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsCompareResponse,
            await self._client.request(
                "GET",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}/{_path_parameter(dataset, explode=False, allow_reserved=False)}/versions/compare",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                params=[
                    *_query_parameter("base", base, style="form", explode=True),
                    *_query_parameter("head", head, style="form", explode=True),
                    *_query_parameter("cursor", cursor, style="form", explode=True),
                    *_query_parameter("hash", hash, style="form", explode=True),
                ],
            ),
        )

    async def list(
        self,
        owner: str,
        *,
        limit: int | NotGiven = NOT_GIVEN,
        include_samples: Literal["true", "false"] | NotGiven = NOT_GIVEN,
        include_image_urls: Literal["true", "false"] | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsListResponse:
        """List datasets.

        Returns datasets owned by the named owner. Private datasets require workspace access.

        Args:
            owner (str): Dataset owner
            limit (int, optional): Maximum datasets to return
            include_samples (Literal["true", "false"], optional): Include sample image previews
            include_image_urls (Literal["true", "false"], optional): Include full-size sample image fallback URLs
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsListResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsListResponse,
            await self._client.request(
                "GET",
                f"/v1/datasets/{_path_parameter(owner, explode=False, allow_reserved=False)}",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                params=[
                    *_query_parameter("limit", limit, style="form", explode=True),
                    *_query_parameter("includeSamples", include_samples, style="form", explode=True),
                    *_query_parameter("includeImageUrls", include_image_urls, style="form", explode=True),
                ],
            ),
        )

    async def create(
        self,
        *,
        dataset: str,
        name: str,
        description: str | NotGiven = NOT_GIVEN,
        metadata: dict[str, Any] | NotGiven = NOT_GIVEN,
        visibility: Literal["public", "private"] | NotGiven = NOT_GIVEN,
        blur_faces: bool | NotGiven = NOT_GIVEN,
        task: Literal["detect", "segment", "semantic", "depth", "classify", "pose", "obb"] | NotGiven = NOT_GIVEN,
        image_count: int | NotGiven = NOT_GIVEN,
        class_names: Sequence[str] | NotGiven = NOT_GIVEN,
        format: Literal["yolo", "coco", "raw", "ndjson"] | NotGiven = NOT_GIVEN,
        tags: Sequence[str] | NotGiven = NOT_GIVEN,
        license: Literal[
            "None",
            "CC0-1.0",
            "PDM-1.0",
            "CC-BY-2.5",
            "CC-BY-3.0",
            "CC-BY-4.0",
            "CC-BY-NC-2.0",
            "CC-BY-NC-3.0",
            "CC-BY-NC-4.0",
            "CC-BY-SA-3.0",
            "CC-BY-SA-4.0",
            "CC-BY-NC-SA-3.0",
            "CC-BY-NC-SA-4.0",
            "CC-BY-ND-4.0",
            "CC-BY-NC-ND-2.0",
            "CC-BY-NC-ND-4.0",
            "Apache-2.0",
            "MIT",
            "BSD-3-Clause",
            "AGPL-3.0",
            "GPL-2.0",
            "GPL-3.0",
            "LGPL-3.0",
            "ODbL-1.0",
            "DbCL-1.0",
            "Research-Only",
            "Other",
        ]
        | NotGiven = NOT_GIVEN,
        owner: str | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsCreateResponse:
        """Create a dataset.

        Creates an empty dataset in your personal workspace or a team workspace. An existing slug is rejected with 409.

        Args:
            dataset (str): Dataset name used in Platform URLs
            name (str): Display name
            description (str, optional): description request value.
            metadata (dict[str, Any], optional): Custom JSON metadata with keys limited to 128 characters and at most 500,000 serialized characters.
            visibility (Literal["public", "private"], optional): Resource visibility
            blur_faces (bool, optional): Automatically blur faces in uploaded images
            task (Literal["detect", "segment", "semantic", "depth", "classify", "pose", "obb"], optional): Dataset task type
            image_count (int, optional): imageCount request value.
            class_names (Sequence[str], optional): classNames request value.
            format (Literal["yolo", "coco", "raw", "ndjson"], optional): Dataset annotation format
            tags (Sequence[str], optional): tags request value.
            license (Literal["None", "CC0-1.0", "PDM-1.0", "CC-BY-2.5", "CC-BY-3.0", "CC-BY-4.0", "CC-BY-NC-2.0", "CC-BY-NC-3.0", "CC-BY-NC-4.0", "CC-BY-SA-3.0", "CC-BY-SA-4.0", "CC-BY-NC-SA-3.0", "CC-BY-NC-SA-4.0", "CC-BY-ND-4.0", "CC-BY-NC-ND-2.0", "CC-BY-NC-ND-4.0", "Apache-2.0", "MIT", "BSD-3-Clause", "AGPL-3.0", "GPL-2.0", "GPL-3.0", "LGPL-3.0", "ODbL-1.0", "DbCL-1.0", "Research-Only", "Other"], optional): Dataset license identifier
            owner (str, optional): Workspace owner
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsCreateResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsCreateResponse,
            await self._client.request(
                "POST",
                "/v1/datasets",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={
                    "dataset": dataset,
                    "name": name,
                    "description": description,
                    "metadata": metadata,
                    "visibility": visibility,
                    "blurFaces": blur_faces,
                    "task": task,
                    "imageCount": image_count,
                    "classNames": class_names,
                    "format": format,
                    "tags": tags,
                    "license": license,
                    "owner": owner,
                },
            ),
        )

    async def import_cvat(
        self,
        *,
        project_ids: Sequence[str],
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsImportCvatResponse:
        """Import projects and tasks from CVAT.

        Imports selected projects and standalone tasks from the connected CVAT account into the API key's workspace.

        Args:
            project_ids (Sequence[str]): projectIds request value.
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsImportCvatResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsImportCvatResponse,
            await self._client.request(
                "POST",
                "/v1/integrations/cvat/import",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"projectIds": project_ids},
            ),
        )

    async def preview_cvat(
        self,
        *,
        api_key: str | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsPreviewCvatResponse:
        """Preview a CVAT import.

        Lists importable projects and standalone tasks with each one's forecast task, for the CVAT account saved in Settings → API Keys.

        Args:
            api_key (str, optional): CVAT access token
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsPreviewCvatResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsPreviewCvatResponse,
            await self._client.request(
                "POST",
                "/v1/integrations/cvat/preview",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"apiKey": api_key},
            ),
        )

    async def import_label_studio(
        self,
        *,
        project_ids: Sequence[int],
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsImportLabelStudioResponse:
        """Import projects from Label Studio.

        Imports selected projects from the connected Label Studio account into the API key's workspace.

        Args:
            project_ids (Sequence[int]): projectIds request value.
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsImportLabelStudioResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsImportLabelStudioResponse,
            await self._client.request(
                "POST",
                "/v1/integrations/label-studio/import",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"projectIds": project_ids},
            ),
        )

    async def preview_label_studio(
        self,
        *,
        api_key: str | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsPreviewLabelStudioResponse:
        """Preview a Label Studio import.

        Lists importable projects with each project's forecast task, for the Label Studio account saved in Settings → API Keys.

        Args:
            api_key (str, optional): Label Studio access token
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsPreviewLabelStudioResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsPreviewLabelStudioResponse,
            await self._client.request(
                "POST",
                "/v1/integrations/label-studio/preview",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"apiKey": api_key},
            ),
        )

    async def import_roboflow(
        self,
        *,
        items: Sequence[dict[str, Any]],
        api_key: str | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsImportRoboflowResponse:
        """Import datasets from Roboflow.

        Imports selected Roboflow dataset versions into the API key's workspace.

        Args:
            api_key (str, optional): Roboflow API key
            items (Sequence[dict[str, Any]]): items request value.
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsImportRoboflowResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsImportRoboflowResponse,
            await self._client.request(
                "POST",
                "/v1/integrations/roboflow/import",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"apiKey": api_key, "items": items},
            ),
        )

    async def preview_roboflow(
        self,
        *,
        api_key: str | NotGiven = NOT_GIVEN,
        timeout: float | tuple[float, float] | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> DatasetsPreviewRoboflowResponse:
        """Preview a Roboflow import.

        Lists the datasets available for import with the Roboflow API key saved in Settings → API Keys.

        Args:
            api_key (str, optional): Roboflow API key
            timeout (float | tuple[float, float], optional): Request timeout override in seconds, or (connect, read).
            extra_headers (dict[str, str], optional): Additional request headers.

        Returns:
            (DatasetsPreviewRoboflowResponse): The API response.

        Raises:
            (APIError): If the API returns an unsuccessful response.
        """
        return cast(
            DatasetsPreviewRoboflowResponse,
            await self._client.request(
                "POST",
                "/v1/integrations/roboflow/preview",
                timeout=timeout,
                extra_headers=extra_headers,
                auth=("Authorization", "Bearer "),
                json={"apiKey": api_key},
            ),
        )
