# Ultralytics 🚀 AGPL-3.0 License - https://ultralytics.com/license
"""Unified Ultralytics CLI: local YOLO commands and Platform SDK operations discovered from the SDK itself."""

from __future__ import annotations

import importlib.util
import inspect
import json
import os
import re
import sys
import time
import types
import typing
import zipfile
from collections.abc import Sequence
from contextlib import ExitStack
from functools import cache
from hashlib import file_digest, md5, sha256
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path, PurePosixPath
from tarfile import TarFile, is_tarfile
from tempfile import TemporaryDirectory
from typing import Any, BinaryIO, Literal, get_args, get_origin, get_type_hints
from urllib.request import Request, urlopen

from . import NOT_GIVEN, APIConnectionError, APIError, NotGiven, Platform
from ._cli_metadata import MULTIPART_FILES

JSON_TYPES = {
    type(None): "null",
    bool: "boolean",
    int: "integer",
    float: "number",
    str: "string",
    list: "array",
}
JSON_TYPES |= {dict: "object", Sequence: "array"}
OFFICIAL_FAMILIES = (
    "yolo26",
    "yolo11",
    "yolov8",
    "yolov5",
)  # public ultralytics/<family> projects on Platform


def platform_url() -> str:
    """Platform origin, read per invocation so ULTRALYTICS_PLATFORM_URL applies after import."""
    return os.getenv(
        "ULTRALYTICS_PLATFORM_URL", "https://platform.ultralytics.com"
    ).rstrip("/")


def kinds(annotation: Any) -> tuple[set[str], list | None]:
    """Map a generated SDK annotation to JSON kinds and literal choices; empty kinds accept any JSON value."""
    if annotation is Any:
        return set(), None
    if annotation is BinaryIO:
        return {"binary"}, None
    origin = get_origin(annotation)
    if origin is Literal:
        values = list(get_args(annotation))
        return {JSON_TYPES[type(value)] for value in values}, values
    if origin in {types.UnionType, typing.Union}:
        members = [member for member in get_args(annotation) if member is not NotGiven]
        parts = [kinds(member) for member in members]
        if any(not part[0] for part in parts):
            return set(), None
        literal = all(
            get_origin(member) is Literal or member is type(None) for member in members
        )
        return set().union(*(part[0] for part in parts)), [
            v for _, c in parts for v in c or [None]
        ] if literal else None
    return {JSON_TYPES[origin or annotation]}, None


def describe(method) -> dict[str, dict]:
    """Argument descriptors from the SDK signature: positional parameters are path parameters."""
    hints = get_type_hints(method)
    result = {}
    for parameter in inspect.signature(method).parameters.values():
        if parameter.name in {"timeout", "extra_headers"}:
            continue
        types_, choices = kinds(hints[parameter.name])
        result[parameter.name] = {
            "types": types_,
            "choices": choices,
            "required": parameter.default is parameter.empty,
            "path": parameter.kind is parameter.POSITIONAL_OR_KEYWORD,
        }
    return result


def assignments(tokens: list[str]) -> dict[str, str | None]:
    """Allow spaces before '=' while preserving empty values and subsequent shell arguments."""
    result = {}
    i = 0
    while i < len(tokens):
        token = tokens[i]
        if i + 1 < len(tokens) and tokens[i + 1].startswith("=") and "=" not in token:
            i += 1
            token += tokens[i]
        key, separator, value = token.partition("=")
        i += 1
        if (key.startswith("-") and token not in {"--help", "-h"}) or not key:
            raise ValueError("Use key=value arguments, not --key value")
        if key in result:
            raise ValueError(f"duplicate argument: {key}")
        result[key] = value if separator else None
    return result


def parse(raw: dict[str, str | None], arguments: dict[str, dict]) -> dict:
    """Convert supplied arguments using the SDK signature; only supplied values reach the SDK."""
    result = {}
    stdin_used = False
    for name, text in raw.items():
        if name not in arguments:
            raise ValueError(
                f"unknown argument: {name}. Valid arguments: {', '.join(arguments)}"
            )
        arg = arguments[name]
        kinds_ = {"string"} if "binary" in arg["types"] else arg["types"]
        if text is None:
            if kinds_ - {"null"} != {"boolean"}:
                raise ValueError(f"{name} requires a value; only booleans may be bare")
            text = "True"
        if text.startswith("@") and (not kinds_ or kinds_ & {"object", "array"}):
            try:
                if text == "@-":
                    if stdin_used:
                        raise ValueError("stdin can supply only one input")
                    stdin_used = True
                    buffer = getattr(sys.stdin, "buffer", None)
                    text = (
                        buffer.read().decode("utf-8-sig")
                        if buffer
                        else sys.stdin.read().removeprefix("\ufeff")
                    )
                else:
                    text = Path(os.path.expanduser(text[1:])).read_text(
                        encoding="utf-8-sig"
                    )
            except (OSError, UnicodeDecodeError) as error:
                raise ValueError(f"{name}: cannot read JSON input") from error
        expected = "|".join(sorted(kinds_)) or "JSON"
        try:
            if text.lower() in {"null", "none"} and (not kinds_ or "null" in kinds_):
                value = None
            elif kinds_ - {"null"} == {"string"}:
                value = text
            elif "boolean" in kinds_ and text.lower() in {"true", "false"}:
                value = text.lower() == "true"
            elif kinds_ - {"null"} == {"integer"}:
                value = int(text)
            elif kinds_ - {"null"} == {"number"}:
                value = float(text)
            else:
                value = json.loads(text)
        except ValueError as error:
            raise ValueError(
                f"{name}: expected {expected}; objects and arrays require valid JSON"
            ) from error
        actual = JSON_TYPES.get(type(value))
        if (
            kinds_
            and actual not in kinds_
            and not (actual == "integer" and "number" in kinds_)
        ):
            raise ValueError(f"{name}: expected {expected}")
        if arg["choices"] is not None and value not in arg["choices"]:
            raise ValueError(f"{name}: choose one of {json.dumps(arg['choices'])}")
        result[name] = value
    missing = [
        n
        for n, a in arguments.items()
        if a["required"] and n not in result and not (a["path"] and n == "owner")
    ]
    if missing:
        raise ValueError(f"missing arguments: {', '.join(missing)}")
    return result


def open_inputs(
    values: dict, arguments: dict[str, dict], files: list[str], stack: ExitStack
) -> dict:
    """Open binary arguments and the multipart body fields the generator identified as binary."""
    fields = [
        (values, name)
        for name, arg in arguments.items()
        if "binary" in arg["types"] and name in values
    ]
    fields += [
        (values["body"], field)
        for field in files
        if isinstance(values.get("body"), dict) and field in values["body"]
    ]
    for container, key in fields:
        value = container[key]
        if not isinstance(value, str) or not value.startswith("@") or value == "@-":
            raise ValueError(f"{key}: binary inputs require @path (not stdin)")
        path = os.path.expanduser(value[1:])
        container[key] = stack.enter_context(open(path, "rb"))  # noqa: SIM115 - caller owns the ExitStack
    return values


def output(value) -> None:
    """Write one complete SDK response to stdout; never fetch additional pages."""
    if isinstance(value, bytes):
        sys.stdout.buffer.write(value)
    elif isinstance(value, str):
        print(value)
    else:
        print(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False))


def without(value, keys: set[str]):
    """Drop the named keys at any depth, so callers can hide bulky fields such as label geometry."""
    if isinstance(value, dict):
        return {k: without(v, keys) for k, v in value.items() if k not in keys}
    return [without(v, keys) for v in value] if isinstance(value, list) else value


def defaults(methods: dict[str, Any]) -> dict[str, list[str]]:
    """Implicit verbs: bare `list`, and `retrieve` when its extra path identifiers are supplied."""
    if "list" not in methods:
        return {}
    result = {"list": []}
    if "retrieve" in methods:
        parents = {
            name for name, arg in describe(methods["list"]).items() if arg["path"]
        }
        identifiers = [
            name
            for name, arg in describe(methods["retrieve"]).items()
            if arg["path"] and name not in parents
        ]
        if identifiers:
            result["retrieve"] = identifiers
    return result


def yolo_args(tokens: list[str], *extra: str) -> dict:
    """Type key=value arguments the way `yolo` does, accepting `extra` workflow keys; Alpha validates their values."""
    from ultralytics.cfg import DEFAULT_CFG_DICT, smart_value
    from ultralytics.utils import YAML
    from ultralytics.utils.checks import check_model_file_from_stem

    raw = assignments(tokens)
    args = YAML.load(Path(raw.pop("cfg")).expanduser()) if raw.get("cfg") else {}
    for key, value in raw.items():
        args[key] = (
            (value or "")
            if key == "export_id"
            else (True if value is None else smart_value(value))
        )
    if unknown := set(args) - set(DEFAULT_CFG_DICT) - {"gpu_type", "save_dir", *extra}:
        raise ValueError(f"Unknown YOLO arguments: {', '.join(sorted(unknown))}")
    args = {
        key: value for key, value in args.items() if value is not None
    }  # null means unset, as in default.yaml
    for key in args.keys() & {"project", "name", "save_dir"}:
        args[key] = str(args[key])
    for value in (
        str(args[key]) for key in args.keys() & {"model", "data"}
    ):  # ultralytics' rule, before any request
        if value.startswith("ul://") and (
            len(parts := value[5:].split("/")) != 3 or not all(parts)
        ):
            raise ValueError(
                f"Invalid Platform URI: {value}. Use ul://owner/project/model or ul://owner/datasets/name"
            )
    if "model" in args and not str(args["model"]).startswith(
        "ul://"
    ):  # URIs may end in a stem
        args["model"] = str(
            check_model_file_from_stem(str(args["model"]))
        )  # yolo26n -> yolo26n.pt, as YOLO does
    return args


def resolve_project(
    client: Platform, project: str | None, *, skip_owner: str | None = None
) -> tuple[str, str]:
    """Return the owner and slug of an existing project, creating the private cloud-training default.

    project= names the same Platform project as in local training: a local path names it by its last folder, an existing
    username before the first slash selects that workspace, and the remaining path joins with dashes.
    """
    from ultralytics.utils.callbacks.platform import _get_project_name, slugify

    owner = client.account.summary()["username"]
    named = _get_project_name(
        types.SimpleNamespace(args=types.SimpleNamespace(project=project, name=None))
    )[0]
    prefix, slash, path = named.partition("/")
    slug = (
        slugify(path.replace("/", "-") if slash else prefix)
        if project
        else "cloud-training"
    )
    if not slug:
        raise ValueError(f"project= has no project name: {project}")
    if slash and prefix and prefix.lower() != owner.lower():
        try:
            owner = client.account.profile(username=prefix.lower())["user"]["username"]
        except APIError as error:
            if error.status_code not in {
                400,
                404,
            }:  # not a username: a local directory, as in local training
                raise
    if owner == skip_owner:
        return owner, slug
    try:
        if (
            client.projects.retrieve(owner, slug)["project"]["visibility"] != "private"
            and project is None
        ):
            raise ValueError(
                "Project cloud-training is public; pass project= or make it private"
            )
    except APIError as error:
        if error.status_code != 404:
            raise
        slug = client.projects.create(
            owner=owner, project=slug, name=slug, visibility="private"
        )["project"]
    return owner, slug


def upload_parts(path: Path, multipart: dict) -> list[dict]:
    """PUT the multipart parts of a file 4 at a time, retrying each part, and return their numbers and ETags."""
    from concurrent.futures import ThreadPoolExecutor

    from ultralytics.utils import TQDM

    size, step = path.stat().st_size, multipart["partSize"]
    bar = TQDM(
        total=size,
        desc=f"Uploading {path.name}",
        unit="B",
        unit_scale=True,
        unit_divisor=1024,
    )

    def put(part: dict) -> dict:
        start = (part["partNumber"] - 1) * step
        length = min(step, size - start)
        for attempt in range(3):
            sent = 0

            def chunks():  # streamed, so parts in flight never sit in memory
                nonlocal sent
                with path.open("rb") as file:
                    file.seek(start)
                    while sent < length and (
                        chunk := file.read(min(1 << 20, length - sent))
                    ):
                        sent += len(chunk)
                        bar.update(len(chunk))
                        yield chunk

            request = Request(
                part["url"],
                data=chunks(),
                headers={"Content-Length": str(length)},
                method="PUT",
            )
            try:
                with urlopen(request, timeout=600) as response:
                    return {
                        "partNumber": part["partNumber"],
                        "etag": response.headers["ETag"],
                    }
            except OSError as error:  # HTTP errors, resets, and timeouts
                bar.update(-sent)
                if attempt == 2:
                    raise OSError(
                        f"Upload failed: {path.name} part {part['partNumber']}: {error}"
                    ) from error
                time.sleep(2 ** (attempt + 1))

    pool = ThreadPoolExecutor(4)
    try:
        return list(pool.map(put, multipart["parts"]))
    finally:
        pool.shutdown(
            cancel_futures=True
        )  # a failed part stops the parts not yet started
        bar.close()


def upload_file(client: Platform, path: Path, asset_type: str, asset_id: str) -> str:
    """Upload one dataset archive or checkpoint and return its completed upload session.

    Platform signs one PUT up to 5 GiB and S3 multipart parts above it.
    """
    from ultralytics.utils.uploads import safe_upload

    signed = client.upload.signed_url(
        body={
            "assetType": asset_type,
            "assetId": asset_id,
            "filename": path.name,
            "contentType": "application/octet-stream",
            "totalBytes": path.stat().st_size,
        }
    )
    if multipart := signed.get("multipart"):
        client.upload.complete(
            session_id=signed["sessionId"], parts=upload_parts(path, multipart)
        )
        return signed["sessionId"]
    if not safe_upload(
        path, signed["uploadUrl"], headers=signed.get("headers"), progress=True
    ):
        raise OSError(
            f"Upload failed: {path.name}"
        )  # reported with its message, like failed downloads
    client.upload.complete(session_id=signed["sessionId"])
    return signed["sessionId"]


def platform_model(client: Platform, model: Any) -> str | None:
    """Return the ul:// URI of a Platform model or hosted official weights; None means a checkpoint to upload."""
    from ultralytics.utils.downloads import GITHUB_ASSETS_NAMES

    model = str(model)
    if model.startswith("ul://"):
        return model
    if Path(
        model
    ).is_file():  # a local file wins over same-named official weights, as in local YOLO
        return None
    if model in GITHUB_ASSETS_NAMES and (
        family := next((f for f in OFFICIAL_FAMILIES if model.startswith(f)), None)
    ):
        try:  # Platform hosts only part of each family, e.g. not the -world or -oiv7 weights
            client.models.retrieve("ultralytics", family, Path(model).stem)
            return f"ul://ultralytics/{family}/{Path(model).stem}"
        except APIError as error:
            if error.status_code != 404:
                raise
    return None


def local_checkpoint(model: Any) -> Path:
    """Validate that model= points to an existing local .pt checkpoint before creating any remote resources."""
    path = Path(str(model)).expanduser()
    if not path.is_file() or path.suffix != ".pt":
        raise ValueError(
            f"model= must be a local .pt file, ul://owner/project/model, or official weights hosted on Platform: {model}"
        )
    return path


def upload_model(client: Platform, path: Path, owner: str, project: str) -> str:
    """Upload a local .pt checkpoint as a model of the project, reusing an unchanged earlier upload, and return its URI."""
    from ultralytics import YOLO
    from ultralytics.utils.callbacks.platform import slugify

    slug, size = slugify(path.stem) or "model", path.stat().st_size

    @cache
    def digest(multipart: bool) -> str:
        """Match a single PUT or the 8 MiB parts used for stored multipart checkpoints."""
        with path.open("rb") as file:
            if not multipart:
                return file_digest(file, lambda: md5(usedforsecurity=False)).hexdigest()
            parts = [
                md5(part, usedforsecurity=False).digest()
                for part in iter(lambda: file.read(8 << 20), b"")
            ]
            return f"{md5(b''.join(parts), usedforsecurity=False).hexdigest()}-{len(parts)}"

    for m in client.models.list(owner, project, limit=100)["models"]:
        if (
            re.fullmatch(rf"{slug}(-\d+)?", m["model"])
            and (m.get("file") or {}).get("size") == size
        ):
            for remote in client.models.files(owner, project, m["model"])["files"]:
                with urlopen(
                    Request(remote["downloadUrl"], headers={"Range": "bytes=0-0"}),
                    timeout=30,
                ) as response:
                    etag = response.headers.get("ETag", "").strip('"')
                    if etag and etag == digest("-" in etag):
                        uri = f"ul://{owner}/{project}/{m['model']}"
                        print(f"Model: {uri} (reused)")
                        return uri
    body = {
        "owner": owner,
        "project": project,
        "model": slug,
        "name": path.stem,
        "task": YOLO(path).task,
    }
    created = client.models.create(body=body)
    upload_file(client, path, "models", created["id"])
    uri = f"ul://{created['owner']}/{created['project']}/{created['model']}"
    print(f"Model: {uri}")
    return uri


def dataset_files(
    dataset: Path, task: str | None
) -> tuple[str, Path | None, dict | None, list[tuple[Path, str]]]:
    """Validate a local dataset and return its name, existing archive (if any), rewritten YAML data, and files.

    Existing archives pass through. A directory without a YAML is a classification dataset of class folders.
    """
    from ultralytics.data.utils import IMG_FORMATS, check_det_dataset, find_dataset_yaml
    from ultralytics.utils import YAML

    source = dataset.resolve()
    if source.is_file() and (zipfile.is_zipfile(source) or is_tarfile(source)):
        return source.stem, source, None, []
    task = task or (
        "classify"
        if source.is_dir()
        and not any(
            f.endswith((".yaml", ".yml"))
            for _, _, files in os.walk(source)
            for f in files
        )
        else "detect"
    )
    yaml_data = None
    if task == "classify":
        root, directories = (
            source,
            [source / split for split in ("train", "val", "test")],
        )
        if not (source / "train").is_dir() or not any(
            (source / split).is_dir() for split in ("val", "test")
        ):
            raise ValueError(
                "Classification data requires train/ and val/ or test/ class directories"
            )
    else:
        yaml_file = find_dataset_yaml(source) if source.is_dir() else source
        if yaml_file.suffix.lower() not in {".yaml", ".yml"}:
            raise ValueError(
                "Local data must be a dataset YAML, directory, ZIP, or TAR archive"
            )
        data = check_det_dataset(str(yaml_file), autodownload=False)
        # declared paths keep symlinked splits under root; abspath also anchors a relative path: key
        root, declared = Path(os.path.abspath(data["path"])), YAML.load(yaml_file)
        declared.setdefault(
            "val", declared.pop("validation", None)
        )  # the alias check_det_dataset renames
        listed = {
            key: declared[key] for key in ("train", "val", "test") if declared.get(key)
        }
        items = [
            value
            for item in listed.values()
            for value in (item if isinstance(item, list) else [item])
        ]
        splits = [Path(os.path.abspath(root / value)) for value in items]
        splits = [  # an absent '../' value resolves back under root, as check_det_dataset does for Roboflow exports
            s
            if s.exists() or not v.startswith("../")
            else Path(os.path.abspath(root / v[3:]))
            for v, s in zip(items, splits)
        ]
        if not all(split.is_dir() and split.is_relative_to(root) for split in splits):
            raise ValueError(
                "Cloud uploads require split directories under the dataset root, not image lists"
            )
        # archive members are relative to root, so absolute or ../ split values are rewritten to match
        relative = {
            value: split.relative_to(root).as_posix()
            for value, split in zip(items, splits)
        }
        declared |= {
            k: [relative[v] for v in i] if isinstance(i, list) else relative[i]
            for k, i in listed.items()
        }
        yaml_data = {key: value for key, value in declared.items() if key != "path"}
        siblings = (
            "labels",
            data.get("masks_dir") or "masks",
            "depth",
        )  # YOLO mirrors images/ per split
        directories = {
            *splits,
            *(  # only below root, so an images/ component of the root itself is kept
                root.joinpath(*(n if p == "images" else p for p in parts))
                for s in splits
                if "images" in (parts := s.relative_to(root).parts)
                for n in siblings
            ),
        }
    allowed, seen = IMG_FORMATS | {"txt", "npy"}, {}
    for directory in directories:
        if not directory.is_dir() or any(
            part.startswith(".") for part in directory.relative_to(root).parts
        ):
            continue
        for current, dirs, names in os.walk(directory):
            dirs[:] = [d for d in dirs if not d.startswith(".")]
            for name in names:
                if (
                    not name.startswith(".")
                    and "." in name
                    and name.rsplit(".", 1)[1].lower() in allowed
                    and (file := Path(current, name)).is_file()
                ):
                    seen[file.relative_to(root).as_posix()] = file
    return root.name, None, yaml_data, [(seen[arc], arc) for arc in sorted(seen)]


def dataset_digest(
    source: Path | list[tuple[Path, str]], destination: Path | None = None
) -> str:
    """Hash an existing archive or dataset files in one pass, writing a ZIP to destination only when uploading."""

    def digest_stream(stream) -> bytes:
        with stream:
            return file_digest(stream, sha256).digest()

    if isinstance(source, Path):
        if zipfile.is_zipfile(
            source
        ):  # names and contents: repacks, copies and checkouts change only dates
            with zipfile.ZipFile(source) as zf:
                members = [
                    (i.filename, digest_stream(zf.open(i)))
                    for i in zf.infolist()
                    if not i.is_dir()
                ]
        else:
            with TarFile.open(source) as tar:
                members = [
                    (
                        m.name,
                        m.linkname,
                        digest_stream(tar.extractfile(m)) if m.isfile() else b"",
                    )
                    for m in tar
                    if not m.isdir()
                ]
    elif destination is None:
        members = [(arc, digest_stream(file.open("rb"))) for file, arc in source]
    else:
        deflate = {"bmp", "dng", "tif", "tiff", "txt", "npy", "yaml"}
        members = []
        with zipfile.ZipFile(destination, "w") as out:
            for file, arc in source:
                info = zipfile.ZipInfo.from_file(file, arc)
                # deflate only formats that may be uncompressed; JPEG, PNG, WebP and the like are stored as is
                info.compress_type = (
                    zipfile.ZIP_DEFLATED
                    if file.suffix[1:].lower() in deflate
                    else zipfile.ZIP_STORED
                )
                h = sha256()
                with file.open("rb") as src, out.open(info, "w") as dst:
                    while chunk := src.read(1 << 20):
                        h.update(chunk)
                        dst.write(chunk)
                members.append((arc, h.digest()))
    return sha256(
        repr(sorted(members, key=lambda m: str(PurePosixPath(m[0])))).encode()
    ).hexdigest()


class CloudJobError(Exception):
    """A cloud job Platform accepted ended without its result: failed, cancelled, gone, or missing its artifact."""


def wait_job(fetch, initial: Any = NOT_GIVEN) -> dict:
    """Poll a submitted cloud job until it stops, drawing epoch progress when the job reports it."""
    from ultralytics.utils.tqdm import TQDM, is_noninteractive_console

    active = {"pending", "untrained", "queued", "starting", "running"}
    plain = (
        is_noninteractive_console()
    )  # CI consoles get one line per epoch; a bar there would print only on close
    bar = last = None
    try:
        while True:
            job = fetch() if initial is NOT_GIVEN else initial
            initial = NOT_GIVEN
            if job is None:
                raise CloudJobError("Cloud job is no longer available")
            progress = job.get("progress") or {}
            if progress.get("totalEpochs") and (
                bar or job["status"] in active
            ):  # epoch bar, drawn at 0 right away
                epoch = progress["currentEpoch"]
                if bar is None:
                    seen = epoch
                    bar = TQDM(
                        total=progress["totalEpochs"],
                        initial=epoch,
                        desc="Training",
                        unit="epoch",
                        mininterval=0,  # the default interval would hide the empty bar until the first epoch finishes
                        disable=plain or None,
                    )
                if (
                    epoch > seen
                ):  # update only on epoch changes so the rate stays accurate
                    bar.update(epoch - seen)
                    seen = epoch
                if (
                    plain and epoch != last
                ):  # the disabled bar prints nothing: report each epoch, the first included
                    print(f"Epoch {epoch}/{progress['totalEpochs']}", flush=True)
                    last = epoch
            elif (
                job["status"] in active and job["status"] != last
            ):  # terminal statuses speak through what follows
                print(f"{job['status'].capitalize()}...", flush=True)
                last = job["status"]
            if job["status"] not in active:
                break
            time.sleep(5)
    finally:
        if bar:
            bar.close()  # also on Ctrl-C, so the interruption message starts on its own line
    if job["status"] != "completed":
        reason = (job.get("error") or {}).get("message")
        raise CloudJobError(
            f"Cloud job {job['status']}{f': {reason}' if reason else ''}"
        )
    return job


def download_file(url: str, target: Path) -> Path:
    """Download a fresh artifact before replacing an existing output file."""
    from ultralytics.utils.downloads import safe_download

    target.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=target.parent) as temporary:
        downloaded = safe_download(url, file=target.name, dir=temporary, unzip=False)
        Path(downloaded).replace(target)
    print(f"Saved: {target}")
    return target


def download_model(client: Platform, uri: str, cfg, *, initial: Any = NOT_GIVEN) -> int:
    """Wait for a model's training and save its checkpoint, arguments, and results under YOLO's save directory."""
    import csv

    from ultralytics import YOLO
    from ultralytics.cfg import get_save_dir
    from ultralytics.utils import YAML

    model_path = uri[5:].split("/")
    try:
        job = wait_job(lambda: client.models.training(*model_path)["job"], initial)
        cfg.task = client.models.retrieve(*model_path)["model"].get("task") or "detect"
        directory = get_save_dir(cfg)
        files = client.models.files(*model_path)["files"]
        if not files:
            raise CloudJobError("Training completed without a downloadable checkpoint")
        checkpoint = YOLO(
            download_file(files[0]["downloadUrl"], directory / "weights" / "best.pt")
        ).ckpt
        if train_args := checkpoint.get("train_args"):
            YAML.save(directory / "args.yaml", train_args)
        if results := checkpoint.get("train_results"):
            with directory.joinpath("results.csv").open("w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(results)
                writer.writerows(zip(*results.values()))
        directory.joinpath("results.json").write_text(json.dumps(job, indent=2))
    except (
        KeyboardInterrupt
    ):  # the remote job is unaffected; every step above can be redone with this command
        print(
            f"Interrupted; run `ul cloud download model={uri}` to resume once training completes",
            file=sys.stderr,
        )
        return 130
    return 0


def cloud_train(client: Platform, tokens: list[str]) -> int:
    """ul cloud train model=yolo26n.pt data=ul://owner/datasets/slug epochs=100 [gpu_type=rtx-4090] [watch]

    Local .pt weights and dataset YAMLs, directories, ZIPs, or TARs are uploaded automatically.
    project= selects the output project; default: private cloud-training.
    Prints the run and its `ul cloud download` command; `watch` follows training and downloads the results instead.
    capture_dataset_version saves an immutable version of the dataset for this run.
    """
    from ultralytics.cfg import DEFAULT_CFG_DICT, TASK2MODEL, get_cfg
    from ultralytics.utils.callbacks.platform import slugify
    from ultralytics.utils.downloads import GITHUB_ASSETS_NAMES

    args = yolo_args(tokens, "watch", "capture_dataset_version")
    if not isinstance(args.get("data"), str) or not args["data"]:
        raise ValueError(
            "data= is required: use a Platform dataset URI or local dataset"
        )
    args.setdefault("model", TASK2MODEL.get(args.get("task"), "yolo26n.pt"))
    args.setdefault("epochs", DEFAULT_CFG_DICT["epochs"])
    cfg = get_cfg(
        DEFAULT_CFG_DICT | args | {"mode": "train"}
    )  # validate local-only arguments before the paid job
    gpu_type, project, name = (
        args.pop("gpu_type", NOT_GIVEN),
        args.pop("project", None),
        args.pop("name", None),
    )
    watch, capture = (
        args.pop("watch", False),
        args.pop("capture_dataset_version", NOT_GIVEN),
    )
    if not isinstance(watch, bool) or (
        capture is not NOT_GIVEN and not isinstance(capture, bool)
    ):
        raise ValueError("watch and capture_dataset_version must be True or False")
    if name and not slugify(name):
        raise ValueError(f"name= has no model name: {name}")
    if (
        gpu_type is not NOT_GIVEN
    ):  # before any upload or resource that a rejected start would leave behind
        parse(
            {"gpu_type": str(gpu_type)},
            {"gpu_type": describe(client.training.start)["gpu_type"]},
        )
    for key in (
        "device",
        "exist_ok",
        "save_dir",
    ):  # local-only arguments; the worker assigns its own GPU
        args.pop(key, None)
    if "cache" in args and not isinstance(args["cache"], str):
        args["cache"] = "ram" if args["cache"] else "false"
    model = args["model"]
    checkpoint = (
        local_checkpoint(model)
        if Path(model).expanduser().is_file()
        or not (model.startswith("ul://") or model in GITHUB_ASSETS_NAMES)
        else None
    )
    local_data = Path(args["data"]).expanduser()
    if (
        not local_data.exists()
    ):  # ul:// URIs and built-in names such as coco8.yaml are resolved by Platform
        local_data = None
    prepared = dataset_files(local_data, args.get("task")) if local_data else None
    owner, project_slug = resolve_project(client, project)
    with TemporaryDirectory(prefix="ul-cloud-train-") as temporary:
        if prepared:  # an unchanged local dataset reuses the Platform dataset its last upload created
            ds_name, archive, yaml_data, files = prepared
            slug, existing = slugify(ds_name) or "dataset", None
            uri = args["data"] = f"ul://{owner}/datasets/{slug}"
            try:
                existing = client.datasets.retrieve(owner, slug)["dataset"]
            except APIError as error:
                if error.status_code != 404:
                    raise
            expected = (
                (existing.get("metadata") or {}).get("ul_cloud_sha256")
                if existing
                else None
            )
            mismatch = f"{uri} exists but is not a ready upload of this data; pass data={uri} or rename it"
            if existing and (existing.get("status") != "ready" or not expected):
                raise ValueError(mismatch)
            if not archive and yaml_data is not None:
                from ultralytics.utils import YAML

                yaml_path = Path(temporary) / "data.yaml"
                YAML.save(yaml_path, yaml_data)
                files = [(yaml_path, "data.yaml"), *files]
            target_zip = (
                None if existing or archive else Path(temporary) / f"{ds_name}.zip"
            )
            digest = dataset_digest(archive or files, target_zip)
            if existing and digest != expected:
                raise ValueError(mismatch)
            print(
                f"Dataset: {uri} ({'reused; Platform edits since its upload are kept' if existing else 'uploading'})"
            )
            if not existing:
                dataset = client.datasets.create(  # Platform infers the task from the labels during ingest
                    owner=owner, dataset=slug, name=ds_name, visibility="private"
                )
                session = upload_file(
                    client, archive or target_zip, "datasets", dataset["id"]
                )
                if target_zip:
                    target_zip.unlink(
                        missing_ok=True
                    )  # free temp archive before ingest polling and watch
                client.datasets.ingest(
                    dataset["owner"], dataset["dataset"], body={"sessionId": session}
                )
                state = {"status": "processing"}
                while state.get("status") == "processing":
                    time.sleep(2)
                    state = client.datasets.retrieve(
                        dataset["owner"], dataset["dataset"]
                    )["dataset"]
                if state.get("status") == "failed":
                    err = state.get("processingError")
                    reason = err.get("message") if isinstance(err, dict) else err
                    raise CloudJobError(
                        f"Dataset ingestion failed; inspect {args['data']}{f': {reason}' if reason else ''}"
                    )
                client.datasets.update(
                    owner,
                    slug,
                    metadata=(state.get("metadata") or {})
                    | {"ul_cloud_sha256": digest},
                )
        if checkpoint:
            args["model"] = upload_model(client, checkpoint, owner, project_slug)
        else:  # hosted official weights map to their public model; other official names stay bare for the worker
            args["model"] = platform_model(client, model) or model
        body = {"owner": owner, "project": project_slug}
        if name:
            body |= {"model": slugify(name), "name": name}
        target = client.models.create(body=body)
        started = client.training.start(
            model_id=target["id"],
            train_args=args,
            gpu_type=gpu_type,
            capture_dataset_version=capture,
        )
        uri = f"ul://{target['owner']}/{target['project']}/{target['model']}"
        print(f"Model: {uri}")
        print(
            f"GPU: {started['gpuType']} at ${started['estimatedCost']['pricePerHour']:.2f}/h, "
            f"estimated {started['billing']['estimatedCostDisplay']}"
        )
        print(f"Run: {platform_url()}/{uri[5:]}")
        if not watch:
            print(f"Download: ul cloud download model={uri}")
            return 0
        return download_model(client, uri, cfg)


def prediction_result(image, path: str, prediction: dict, names: dict, task: str, args):
    """Adapt Platform summaries to YOLO Results so its plotting and saving stay the single owner."""
    import base64

    import cv2
    import numpy as np
    from ultralytics.engine.results import Results
    from ultralytics.utils.ops import xyxyxyxy2xywhr

    rows, values = prediction["results"], {}
    if task == "classify":
        if rows:
            values["probs"] = np.zeros(
                max(row["class"] for row in rows) + 1, dtype=np.float32
            )
            for row in rows:
                values["probs"][row["class"]] = row["confidence"]
    elif task not in {"semantic", "depth"}:
        if (
            args.classes is not None
        ):  # Platform predicts every class; apply YOLO's class filter and detection cap here
            classes = (
                {args.classes} if isinstance(args.classes, int) else set(args.classes)
            )
            rows = [row for row in rows if row["class"] in classes]
        rows = rows[: args.max_det]
        box_keys = ("x1", "y1", "x2", "y2", "x3", "y3", "x4", "y4")[
            : 8 if task == "obb" else 4
        ]
        boxes = np.array(
            [[row["box"][k] for k in box_keys] for row in rows], dtype=np.float32
        ).reshape(-1, len(box_keys))
        if task == "obb":
            boxes = xyxyxyxy2xywhr(boxes)
        scores = np.array(
            [[r["confidence"], r["class"]] for r in rows], dtype=np.float32
        ).reshape(-1, 2)
        values["obb" if task == "obb" else "boxes"] = np.concatenate(
            (boxes, scores), axis=1
        )
        if any((seg := r.get("segments")) and seg["x"] for r in rows):
            masks = np.zeros((len(rows), *image.shape[:2]), np.uint8)
            for i, r in enumerate(rows):
                if (seg := r.get("segments")) and seg["x"]:
                    cv2.fillPoly(
                        masks[i],
                        [np.column_stack((seg["x"], seg["y"])).astype(np.int32)],
                        1,
                    )
            values["masks"] = masks
        if first := next(
            (kp for r in rows if (kp := r.get("keypoints")) and kp["x"]), None
        ):
            dims = (
                ("x", "y", "visible")
                if any(
                    "visible" in kp
                    for r in rows
                    if (kp := r.get("keypoints")) and kp["x"]
                )
                else ("x", "y")
            )
            kpts = np.zeros((len(rows), len(first["x"]), len(dims)), dtype=np.float32)
            for i, r in enumerate(rows):
                if (kp := r.get("keypoints")) and kp["x"]:
                    for j, k in enumerate(dims):
                        if k in kp:
                            kpts[i, :, j] = kp[k]
            values["keypoints"] = kpts
    for key in ("semantic_mask", "depth"):
        if key in prediction:
            encoded = prediction[key]
            pixels = cv2.imdecode(
                np.frombuffer(base64.b64decode(encoded["data"]), np.uint8),
                cv2.IMREAD_UNCHANGED,
            )
            if key == "depth":
                pixels = (
                    pixels.astype(np.float32)
                    * encoded["max"]
                    / (255 if encoded["bits"] == 8 else 65535)
                )
            if pixels.shape[:2] != image.shape[:2]:
                interp = (
                    cv2.INTER_NEAREST if key == "semantic_mask" else cv2.INTER_LINEAR
                )
                pixels = cv2.resize(
                    pixels, (image.shape[1], image.shape[0]), interpolation=interp
                )
            values[key] = pixels
    return Results(image, path, names, speed=prediction["speed"], **values)


def save_predictions(source: Path, response: dict, args: dict) -> None:
    """Reuse YOLO's image/video, label, crop, and display writers without running local inference."""
    from ultralytics.cfg import DEFAULT_CFG_DICT
    from ultralytics.data.build import load_inference_source
    from ultralytics.engine.predictor import BasePredictor
    from ultralytics.nn.autobackend import default_class_names

    names = default_class_names() | {
        r["class"]: r["name"] for image in response["images"] for r in image["results"]
    }
    if (task := response["metadata"].get("task")) is None:  # optional in the contract
        raise ValueError(
            "Platform did not report the model task, so predictions cannot be converted"
        )
    writer = BasePredictor(
        cfg=DEFAULT_CFG_DICT | args | {"task": task, "mode": "predict"}
    )
    options, directory = writer.args, writer.save_dir
    writer.dataset = dataset = load_inference_source(
        str(source), batch=1, vid_stride=options.vid_stride
    )
    writer.source_type = (
        dataset.source_type
    )  # setup_source() state that save_predicted_images() reads
    if options.save or options.save_txt or options.save_crop:
        directory.mkdir(parents=True, exist_ok=True)
        directory.joinpath("results.json").write_text(json.dumps(response, indent=2))
    try:
        # write_results() needs state that only the inference loop initializes, so call its public writers directly
        for (paths, images, info), prediction in zip(
            dataset, response["images"], strict=True
        ):
            result = prediction_result(
                images[0], paths[0], prediction, names, task, options
            )
            if options.verbose:  # YOLO's per-image line, minus the inference shape Platform does not report
                print(f"{info[0]}{result.verbose()}{result.speed['inference']:.1f}ms")
            frame = dataset.frame if dataset.mode == "video" else None
            stem = source.stem if frame is None else f"{source.stem}_{frame}"
            if options.save or options.show:
                writer.plotted_img = result.plot(
                    line_width=options.line_width,
                    boxes=options.show_boxes,
                    conf=options.show_conf,
                    labels=options.show_labels,
                )
            if options.save_txt:
                (directory / "labels" / f"{stem}.txt").unlink(missing_ok=True)
                result.save_txt(
                    directory / "labels" / f"{stem}.txt", save_conf=options.save_conf
                )
            if options.save_crop:
                result.save_crop(save_dir=directory / "crops", file_name=stem)
            if options.show:
                writer.show(str(source))
            if options.save:
                writer.save_predicted_images(directory / source.name, frame)
    finally:
        for video in writer.vid_writer.values():
            video.release()
        if getattr(dataset, "cap", None) is not None:
            dataset.cap.release()
    if directory.exists():
        print(f"Results saved to {directory}")


def cloud_predict(client: Platform, tokens: list[str]) -> int:
    """ul cloud predict model=ul://owner/project/model source=image.jpg [conf=0.25 iou=0.5 imgsz=640]

    source= is one image/video file or URL; conf/iou/imgsz/vid_stride run on Platform, classes/max_det apply locally.
    Saves annotated output, with optional save_txt/save_crop/save_frames.
    project=, name=, save_dir=, and exist_ok= control local outputs as in YOLO.
    """
    from ultralytics.cfg import check_cfg
    from ultralytics.data.build import check_source

    args = yolo_args(tokens)
    check_cfg(args)
    source = check_source(str(args.pop("source", "")))[
        0
    ]  # newer YOLO decodes extensionless image URLs to a list
    if (
        not isinstance(source, str)
        or not (source := Path(source).expanduser()).is_file()
    ):
        raise ValueError(
            "source= must be a local image or video file, or a URL with an image or video extension"
        )
    model, project = args.pop("model", "yolo26n.pt"), args.pop("project", None)
    local_args = args | {"model": model, "project": project}
    uri = platform_model(client, model) or upload_model(
        client, local_checkpoint(model), *resolve_project(client, project)
    )
    owner, project, model = uri[5:].split("/")
    # YOLO options the endpoint accepts
    options = {
        key: args[key] for key in ("conf", "iou", "imgsz", "vid_stride") if key in args
    }
    with source.open("rb") as file:
        response = client.models.predict(
            owner, project, model, body={"file": file, **options, "normalize": False}
        )
    save_predictions(source, response, local_args)
    return 0


def cloud_export(client: Platform, tokens: list[str]) -> int:
    """ul cloud export model=ul://owner/project/model format=onnx [imgsz=640 quantize=16 gpu_type=rtx-4090]

    Waits for the export (or resumes export_id=), downloads to save_dir= or project=, else beside local weights or cwd.
    Replaces an existing artifact only after a successful download; name= retains its export-target meaning.
    """
    args = yolo_args(tokens, "export_id")
    model, project, export_id = (
        args.pop("model", "yolo26n.pt"),
        args.pop("project", None),
        args.pop("export_id", None),
    )
    if export_id == "":
        raise ValueError("export_id= requires a value")
    if export_id is not None and not model.startswith("ul://"):
        raise ValueError(
            "export_id= requires the model URI printed by the original export"
        )
    gpu_type, fmt = args.pop("gpu_type", NOT_GIVEN), args.pop("format", "torchscript")
    if (
        export_id is None
    ):  # before any upload or clone that a rejected export would leave behind
        check = {"format": str(fmt)} | (
            {"gpu_type": str(gpu_type)} if gpu_type is not NOT_GIVEN else {}
        )
        export_args = describe(client.exports.create)
        parse(check, {key: export_args[key] for key in check})
    hosted = platform_model(client, model)
    directory = Path(
        args.get("save_dir") or project or (Path(model).parent if not hosted else ".")
    )
    uri = hosted or upload_model(
        client, local_checkpoint(model), *resolve_project(client, project)
    )
    if (
        export_id is None and hosted and uri.startswith("ul://ultralytics/")
    ):  # exports require your own copy of official weights
        owner, slug = resolve_project(client, project, skip_owner="ultralytics")
        if owner != "ultralytics":
            clone = client.models.clone(
                *uri[5:].split("/"), owner_body=owner, project_body=slug
            )
            uri = f"ul://{clone['owner']}/{clone['project']}/{clone['model']}"
            print(f"Model: {uri}")
    owner, project, model = uri[5:].split("/")
    ignored = args.keys() & {"save", "plots", "workers", "cache"}
    if ignored:
        print(
            f"Warning: cloud export ignores local options: {', '.join(sorted(ignored))}.",
            file=sys.stderr,
        )
    for key in ("save_dir", "device", "exist_ok", "mode", "task", *ignored):
        args.pop(key, None)
    if export_id is None:
        job = client.exports.create(
            owner, project, model, format=fmt, gpu_type=gpu_type, args=args
        )
        print(
            f"Export: {job['id']} ({job['status']}{' on ' + job['gpuType'] if job.get('gpuType') else ''})"
        )
        export_id = job["id"]
    try:
        job = wait_job(
            lambda: client.exports.retrieve(owner, project, model, export_id)["export"]
        )
        output(job)
        file = job.get("file") or {}
        if not file.get("downloadUrl") or not file.get("downloadFilename"):
            raise CloudJobError("Export completed without a download URL or filename")
        download_file(
            file["downloadUrl"],
            directory.expanduser() / Path(file["downloadFilename"]).name,
        )
    except (
        KeyboardInterrupt
    ):  # the remote export is unaffected; this command reattaches and downloads it
        print(
            f"Interrupted; run `ul cloud export model={uri} export_id={export_id}` to resume",
            file=sys.stderr,
        )
        return 130
    return 0


def cloud_download(client: Platform, tokens: list[str]) -> int:
    """ul cloud download model=ul://owner/project/model [project=runs/detect name=train exist_ok=True]
    ul cloud download data=ul://owner/datasets/slug [save_dir=path]

    Waits for training to finish, then saves weights/best.pt, args.yaml, results.csv, and results.json under YOLO's
    save directory, exactly as `ul cloud train ... watch` does.
    data= instead downloads the full dataset as YOLO files under save_dir=, then project=, else YOLO's datasets
    directory, and prints the path to train with; rerun after an interruption to reuse completed downloads.
    """
    from ultralytics.cfg import DEFAULT_CFG_DICT, get_cfg

    args = yolo_args(tokens)
    if "data" in args:
        if unsupported := args.keys() - {"data", "save_dir", "project"}:
            raise ValueError(
                f"Unsupported dataset download arguments: {', '.join(sorted(unsupported))}"
            )
        uri = str(args["data"])
        if not uri.startswith("ul://") or uri.split("/")[3] != "datasets":
            raise ValueError("data= must be a ul://owner/datasets/slug URI")
        import asyncio

        from ultralytics.data.converter import convert_ndjson_to_yolo

        directory = args.get("save_dir") or args.get("project")
        try:
            path = asyncio.run(
                convert_ndjson_to_yolo(
                    uri, Path(directory).expanduser() if directory else None
                )
            )
        except RuntimeError as error:  # incomplete image downloads
            raise CloudJobError(str(error)) from error
        print(f"Dataset ready: data={path.resolve()}")
        return 0
    uri = str(args.get("model", ""))
    if not uri.startswith("ul://"):
        raise ValueError("model= must be a ul://owner/project/model URI")
    cfg = get_cfg(DEFAULT_CFG_DICT | args | {"mode": "train"})
    job = client.models.training(*uri[5:].split("/"))["job"]
    if (job or {}).get("status") in {"pending", "untrained"}:
        raise CloudJobError(
            f"{uri} has not been trained yet; start training with `ul cloud train`"
        )
    return download_model(client, uri, cfg, initial=job)


CLOUD_COMMANDS = {
    "train": cloud_train,
    "predict": cloud_predict,
    "export": cloud_export,
    "download": cloud_download,
}


def dispatch(tokens: list[str]) -> int:
    """Execute one SDK operation, inferring only a missing resource-path owner."""
    tokens = list(tokens)
    if tokens and tokens[0] in CLOUD_COMMANDS:
        if len(tokens) == 1 or any(
            token in {"help", "--help", "-h"} for token in tokens
        ):
            print(inspect.getdoc(CLOUD_COMMANDS[tokens[0]]))
            return 0
        try:
            with Platform(base_url=platform_url()) as client:
                return CLOUD_COMMANDS[tokens[0]](client, tokens[1:])
        except (
            AssertionError,
            SyntaxError,
            TypeError,
        ) as error:  # ultralytics reports invalid inputs this way
            raise ValueError(error) from error
        except ImportError as error:  # the installed ultralytics predates the helpers these workflows reuse
            raise ValueError(
                f"{error}. Update it: pip install -U ultralytics"
            ) from error
    with ExitStack() as stack:
        client = stack.enter_context(Platform(base_url=platform_url()))
        resources = {
            name.replace("_", "-"): {
                method.replace("_", "-"): member
                for method, member in inspect.getmembers(resource, inspect.ismethod)
                if not method.startswith("_")
            }
            for name, resource in vars(client).items()
            if not name.startswith("_")
        }
        resource = (
            tokens.pop(0)
            if tokens and tokens[0] not in {"help", "--help", "-h"}
            else None
        )
        if resource is not None and resource not in resources:
            raise ValueError("Unknown command; use --help to list API operations")
        methods = resources[resource] if resource is not None else {}
        method = tokens.pop(0) if tokens and tokens[0] in methods else None
        raw = assignments(tokens)
        omit = {key.strip() for key in (raw.pop("omit", None) or "").split(",")} - {""}
        help_requested = any(
            key in {"help", "--help", "-h"} and value is None
            for key, value in raw.items()
        )
        if resource is not None and method is None and not help_requested:
            implicit = defaults(methods)
            method = next(
                (
                    name
                    for name, keys in implicit.items()
                    if keys and any(key in raw for key in keys)
                ),
                None,
            )
            method = method or ("list" if "list" in implicit else None)
        if method is None and tokens and not help_requested:
            raise ValueError(
                f"Choose a resource operation before supplying arguments. Valid {resource} operations: {', '.join(methods)}"
            )
        if method is None or help_requested:
            if CLOUD_COMMANDS:
                print(
                    f"ul cloud {'|'.join(CLOUD_COMMANDS)} key=value ... — YOLO workflows on Platform"
                )
            print(
                "<resource> [operation] key=value ... [omit=key,...] (path owner defaults to the logged-in username; "
                "omit drops those keys from JSON output at any depth)"
            )
            listing = (
                {resource: {method: methods[method]} if method else methods}
                if resource
                else resources
            )
            for resource_name, members in listing.items():
                for method_name, member in members.items():
                    doc = inspect.getdoc(member) or ""
                    print(
                        f"  {resource_name} {method_name}: {doc.partition(chr(10))[0].rstrip('.')}"
                    )
                    if method is not None:
                        for line in doc.splitlines()[1:]:
                            if not line.startswith(
                                ("    timeout (", "    extra_headers (")
                            ):
                                print(line)
            return 0
        arguments = describe(methods[method])
        values = parse(raw, arguments)
        key = f"{resource.replace('-', '_')}.{method.replace('-', '_')}"
        open_inputs(values, arguments, MULTIPART_FILES.get(key, []), stack)
        # Only the basename of an opened upload is sent in the multipart request.
        json.dumps(
            values,
            default=lambda file: Path(file.name).name,
            ensure_ascii=False,
            allow_nan=False,
        ).encode()
        if "owner" not in values and arguments.get("owner", {}).get("path"):
            username = client.account.summary().get("username")
            if not isinstance(username, str) or not username:
                raise ValueError("Could not infer owner; supply owner= explicitly")
            values["owner"] = username
        result = methods[method](**values)
        output(without(result, omit) if omit else result)
    return 0


def main(argv: list[str] | None = None) -> int:
    """Run the unified CLI and translate SDK errors into process exit codes."""
    for stream in (sys.stdout, sys.stderr):
        if (
            hasattr(stream, "reconfigure")
            and (stream.encoding or "").lower().replace("-", "") != "utf8"
        ):
            stream.reconfigure(
                encoding="utf-8",
                errors="backslashreplace" if stream is sys.stderr else "strict",
            )
    args = list(sys.argv[1:] if argv is None else argv)
    try:
        if not args or args in (["help"], ["--help"], ["-h"]):
            workflows = (
                f"ul cloud {'|'.join(CLOUD_COMMANDS)} key=value ...\n"
                if CLOUD_COMMANDS
                else ""
            )
            print(
                "ul login API_KEY | logout | version\n"
                "ul train|val|predict|export|track|benchmark key=value ...\n"
                "ul settings|checks|cfg|copy-cfg|solutions ...\n"
                f"{workflows}"
                "ul cloud <resource> [operation] key=value ...\n"
                "Login/logout and local commands require ultralytics. Use ul cloud --help to list API commands.\n"
                "Omitted path owners default to the logged-in username. No --key value options."
            )
            return 0
        if args in (["version"], ["--version"]):
            print(f"ultralytics-platform {version('ultralytics-platform')}")
            try:
                print(f"ultralytics {version('ultralytics')}")
            except PackageNotFoundError:
                print("ultralytics not installed")
            return 0
        workflow = args[0] == "cloud" and len(args) > 1 and args[1] in CLOUD_COMMANDS
        if (args[0] != "cloud" or workflow) and importlib.util.find_spec(
            "ultralytics"
        ) is None:
            raise ValueError(
                "This command requires ultralytics. Install it in this environment: pip install ultralytics"
            )
        if args[0] == "cloud":
            return dispatch(args[1:])
        original = sys.argv[:]
        try:
            # YOLO aliases sys.argv as ARGV and recognizes its executable name in prediction paths.
            sys.argv[:] = ["yolo", *args]
            from ultralytics.cfg import entrypoint

            entrypoint()
        finally:
            sys.argv[:] = original
        return 0
    except APIError as error:
        body = error.json
        detail = body.get("error") if isinstance(body, dict) else None
        message = f"API request failed (HTTP {error.status_code}){f': {detail}' if isinstance(detail, str) else '.'}"
        if error.status_code == 401:
            message += (
                f"\nCreate an API key at {platform_url()}/settings?tab=api-keys and run `ul login API_KEY`. "
                "ULTRALYTICS_API_KEY overrides the saved key, so update or unset it if it is set."
            )
        print(message, file=sys.stderr)
        return 1
    except APIConnectionError as error:
        print(f"Request to {platform_url()} failed: {error}", file=sys.stderr)
        return 1
    except CloudJobError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    except (ValueError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2
    except KeyboardInterrupt:
        print("Interrupted.", file=sys.stderr)
        return 130


if __name__ == "__main__":
    raise SystemExit(main())
