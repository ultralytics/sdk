# Ultralytics 🚀 AGPL-3.0 License - https://ultralytics.com/license
"""Exercise CLI mutation boundaries through the installed module and real loopback HTTP."""

from __future__ import annotations

import importlib.util
import json
import os
import re
import subprocess
import sys
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

import pytest

# The contract's path prefix, which the generated client requests
API = (
    "/"
    + next(
        iter(
            json.loads((Path(__file__).parents[1] / "openapi.json").read_text())[
                "paths"
            ]
        )
    ).split("/")[1]
)


@contextmanager
def loopback(reply, port=0):
    """Serve `reply(handler, body) -> (status, JSON payload or raw bytes[, headers])` on loopback and yield its URL."""

    class Receiver(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_GET(self):
            status, payload, *headers = reply(
                self, self.rfile.read(int(self.headers.get("Content-Length", 0)))
            )
            self.send_response(status)
            for name, value in dict(*headers).items():
                self.send_header(name, value)
            if not isinstance(payload, bytes):
                self.send_header("Content-Type", "application/json")
                payload = json.dumps(payload).encode()
            self.end_headers()
            self.wfile.write(payload)

        do_POST = do_PATCH = do_PUT = do_GET

    server = ThreadingHTTPServer(("127.0.0.1", port), Receiver)
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown()
        server.server_close()
        thread.join()


@pytest.mark.xdist_group(
    "wake"
)  # binds the On Premise worker's fixed port, which cloud train also wakes
def test_cli_wire_and_auth(tmp_path):
    requests = []

    def reply(handler, body):
        requests.append((handler.command, handler.path, dict(handler.headers), body))
        if handler.headers.get("Authorization") == "Bearer invalid":
            return 401, b"sensitive upstream response"
        if handler.path == f"{API}/training/start" and json.loads(body)[
            "trainArgs"
        ] == {"epochs": 100}:
            return 422, {"error": "model and data are required 🚀"}
        return 200, {
            "username": "jane"
        } if handler.path == f"{API}/account/summary" else {"ok": "🚀"}

    with loopback(reply) as url:
        env = {
            **os.environ,
            "PYTHONIOENCODING": "cp1252",
            "PYTHONUTF8": "0",
            "HOME": str(tmp_path),
            "USERPROFILE": str(tmp_path),
            "YOLO_CONFIG_DIR": str(tmp_path),
            "ULTRALYTICS_API_KEY": "",
            "ULTRALYTICS_PLATFORM_URL": url,
        }

        def run(*args, input=None):
            return subprocess.run(
                [sys.executable, "-m", "ultralytics_platform.cli", *args],
                env=env,
                input=input,
                encoding="utf-8",
                capture_output=True,
                timeout=20,
                check=False,
            )

        settings = tmp_path / "Ultralytics" / "settings.json"
        settings.parent.mkdir()
        saved = {"api_key": "ul_" + "a" * 40, "runs_dir": "custom runs"}
        settings.write_text(json.dumps(saved))
        assert json.loads(run("cloud", "datasets", "limit=0", "omit=ok").stdout) == {}
        assert [item[1] for item in requests[-2:]] == [
            f"{API}/account/summary",
            f"{API}/datasets/jane?limit=0",
        ]
        assert requests[-1][2]["Authorization"] == f"Bearer {saved['api_key']}"
        env["ULTRALYTICS_API_KEY"] = "environment-key"
        count = len(requests)
        assert (
            run(
                "cloud", "exports", "owner=team", "project=p", "model=m", "export_id=e"
            ).returncode
            == 0
        )
        assert len(requests) == count + 1 and requests[-1][:2] == (
            "GET",
            f"{API}/models/team/p/m/exports/e",
        )
        assert requests[-1][2]["Authorization"] == "Bearer environment-key"
        env["ULTRALYTICS_API_KEY"] = ""
        count = len(requests)
        for name in (["name=token="], ["name="], ["name", "="]):
            for flag in ("help", "--help", "-h"):
                help_result = run(
                    "cloud", "projects", "create", "project=p", *name, flag
                )
                assert help_result.returncode == 0 and "name (" in help_result.stdout
                assert (
                    "timeout (" not in help_result.stdout
                    and "extra_headers (" not in help_result.stdout
                )
        for arguments in (
            ["model=m"],
            ["project=p", "model=m", "epochs=True"],
            ["project=p", "model=m", "starred=0"],
        ):
            assert run("cloud", "models", "update", *arguments).returncode == 2
        assert run("cloud", "datasets", "dataset=coco8", "limit=1").returncode == 2
        failed = run("cloud", "datasets", "images", "dataset=d", "limit=private-value")
        assert failed.returncode == 2 and "private-value" not in failed.stderr
        for invalid in ("NaN", "Infinity", "-Infinity", "1e999", '"\\ud800"'):
            failed = run(
                "cloud",
                "models",
                "predict",
                "project=p",
                "model=m",
                f'body={{"nested":[{invalid}]}}',
            )
            assert failed.returncode == 2
        assert len(requests) == count
        assert (
            run("cloud", "projects", "create", "project=p", "name=--help").returncode
            == 0
        )
        assert json.loads(requests[-1][3])["name"] == "--help"
        result = run(
            "cloud",
            "models",
            "update",
            "owner=jane",
            "project=p",
            "model=m",
            "starred=False",
            "epochs=0",
            "color=null",
            "license=None",
        )
        assert result.returncode == 0 and json.loads(result.stdout) == {"ok": "🚀"}
        assert json.loads(requests[-1][3]) == {
            "starred": False,
            "epochs": 0,
            "color": None,
            "license": "None",
        }
        for name in (["name="], ["name", "="]):
            result = run(
                "cloud",
                "models",
                "update",
                "owner=jane",
                "project=p",
                "model=m",
                *name,
                "starred",
            )
            assert result.returncode == 0 and json.loads(requests[-1][3]) == {
                "name": "",
                "starred": True,
            }
        image = tmp_path / "image with spaces.jpg"
        image.write_bytes(b"\xff\xd8binary image contents")
        request = tmp_path / "request.json"
        request.write_text(
            "\ufeff"
            + json.dumps({"file": "@~/image with spaces.jpg", "normalize": False}),
            "utf-8",
        )
        result = run(
            "cloud",
            "deployments",
            "predict",
            "deployment=production",
            "body=@~/request.json",
        )
        assert (
            result.returncode == 0
            and requests[-1][1] == f"{API}/deployments/jane/production/predict"
        )
        assert (
            b"binary image contents" in requests[-1][3] and b"false" in requests[-1][3]
        )
        result = run(
            "cloud",
            "models",
            "predict",
            "project=p",
            "model=m",
            "body=@-",
            input='\ufeff{"source":"猫.jpg"}',
        )
        assert result.returncode == 0 and requests[-1][3] == b"source=%E7%8C%AB.jpg"
        count = len(requests)
        failed = run(
            "cloud", "models", "predict", "project=p", "model=m", f"body=@{image}"
        )
        assert failed.returncode == 2 and "binary image" not in failed.stderr
        result = run(
            "cloud",
            "models",
            "update",
            "project=p",
            "model=m",
            "metadata=@-",
            "train_args=@-",
            input="{}",
        )
        assert result.returncode == 2 and len(requests) == count
        wakes = []

        def wake(handler, body):
            wakes.append((handler.path, handler.headers["Origin"]))
            return 204, b""

        with loopback(wake, 8765):  # the On Premise worker's fixed local port
            failed = run(
                "cloud", "training", "start", "model_id=m", 'train_args={"epochs":100}'
            )
            assert (
                failed.returncode == 1
                and "HTTP 422): model and data are required 🚀" in failed.stderr
            )
            for arguments in (
                ["training", "start", "model_id=m", "train_args={}"],
                ["datasets", "ingest", "dataset=d", "body={}"],
            ):
                result = run("cloud", *arguments)
                assert result.returncode == 0 and json.loads(result.stdout) == {
                    "ok": "🚀"
                }
        assert (
            wakes == [("/wake", url)] * 2
        )  # only successful job creations wake, not failures or the owner lookup
        env["ULTRALYTICS_API_KEY"] = "invalid"
        failed = run("cloud", "account", "summary")
        assert failed.returncode == 1 and "sensitive" not in failed.stderr
        assert json.loads(settings.read_text()) == saved


def test_cloud_predict_saves_outputs(tmp_path):
    if (
        importlib.util.find_spec("ultralytics") is None
    ):  # never import it here: that could reset the real settings
        pytest.skip("ul cloud predict requires ultralytics")
    import cv2
    import numpy as np

    frame = np.full((48, 64, 3), 128, np.uint8)
    video, image = tmp_path / "clip.mp4", tmp_path / "image.jpg"
    writer = cv2.VideoWriter(str(video), cv2.VideoWriter_fourcc(*"mp4v"), 10, (64, 48))
    for _ in range(6):
        writer.write(frame)
    writer.release()
    cv2.imwrite(str(image), frame)
    posts = []

    def reply(handler, body):
        posts.append(handler.path)
        stride = (
            int(match[1])
            if (match := re.search(rb'name="vid_stride"\r\n\r\n(\d+)', body))
            else 1
        )
        box = {"x1": 8, "y1": 8, "x2": 40, "y2": 32}
        speed = {"preprocess": 1.0, "inference": 1.0, "postprocess": 1.0}
        video = handler.path == f"{API}/models/jane/p/video/predict"
        images = [  # like Platform, predict every stride-th video frame; each class is its frame index
            {
                "results": [
                    {"class": i, "name": str(i), "confidence": 0.9, "box": box}
                ],
                "speed": speed,
            }
            for i in (range(stride - 1, 6, stride) if video else [0])
        ]
        return 200, {"metadata": {"task": "detect"}, "images": images}

    with loopback(reply) as url:
        env = {
            **os.environ,
            "YOLO_CONFIG_DIR": str(tmp_path),
            "ULTRALYTICS_API_KEY": "key",
            "ULTRALYTICS_PLATFORM_URL": url,
        }

        def run(model, source, *args):
            command = [
                sys.executable,
                "-m",
                "ultralytics_platform.cli",
                "cloud",
                "predict",
                f"model=ul://jane/p/{model}",
            ]
            command += [
                f"source={source}",
                f"project={tmp_path / 'runs'}",
                f"name={model}",
                *args,
            ]
            return subprocess.run(
                command,
                env=env,
                cwd=tmp_path,
                text=True,
                capture_output=True,
                timeout=120,
                check=False,
            )

        result = run("video", video, "vid_stride=0")
        assert result.returncode == 2 and not posts, result.stderr
        result = run("video", video, "vid_stride=2", "save_txt=True", "save_crop=True")
        assert result.returncode == 0, result.stderr
        output = tmp_path / "runs" / "video"
        labels = [
            (output / "labels" / f"clip_{k}.txt").read_text().split()[0]
            for k in (1, 2, 3)
        ]
        assert (
            labels == ["1", "3", "5"] and len(list((output / "labels").iterdir())) == 3
        )
        assert (output / "crops" / "3" / "clip_2.jpg").is_file()
        capture = cv2.VideoCapture(
            str(next(output.glob("clip.*")))
        )  # .mp4 on macOS, .avi elsewhere
        assert (
            capture.get(cv2.CAP_PROP_FRAME_COUNT),
            capture.get(cv2.CAP_PROP_FPS),
        ) == (3, 5)
        capture.release()
        result = run("image", image)
        assert result.returncode == 0, result.stderr
        assert (tmp_path / "runs" / "image" / "image.jpg").is_file()


@pytest.mark.parametrize(
    "workflow", [pytest.param("train", marks=pytest.mark.xdist_group("wake")), "export"]
)
def test_cloud_workflows(tmp_path, workflow):
    if (
        importlib.util.find_spec("ultralytics") is None
    ):  # never import it here: that could reset the real settings
        pytest.skip("ul cloud workflows require ultralytics")
    requests = []
    job = {
        "id": "e1",
        "status": "completed",
        "file": {"downloadUrl": "", "downloadFilename": "m.onnx"},
    }
    replies = {
        f"{API}/account/summary": {"username": "jane"},
        f"{API}/projects/jane/cloud-training": {"project": {"visibility": "private"}},
        f"{API}/models": {
            "id": "m1",
            "owner": "jane",
            "project": "cloud-training",
            "model": "run",
        },
        f"{API}/training/start": {
            "gpuType": "rtx-4090",
            "estimatedCost": {"pricePerHour": 0.5},
            "billing": {"estimatedCostDisplay": "$1.00"},
        },
        f"{API}/models/jane/p/m/exports": {
            "id": "e1",
            "status": "queued",
            "gpuType": "rtx-4090",
        },
        f"{API}/models/jane/p/m/exports/e1": {"export": job},
        "/files/m.onnx": b"onnx bytes",
        f"{API}/models/jane/p/m/training": {"job": {"status": "completed"}},
        f"{API}/models/jane/p/m": {"model": {"task": "detect"}},
        f"{API}/models/jane/p/m/files": {"files": []},
    }

    def reply(handler, body):
        requests.append((handler.command, handler.path, body))
        return 200, replies[handler.path.partition("?")[0]]

    with loopback(reply) as url:
        job["file"]["downloadUrl"] = f"{url}/files/m.onnx"
        env = {
            **os.environ,
            "YOLO_CONFIG_DIR": str(tmp_path),
            "ULTRALYTICS_API_KEY": "key",
        }
        env["ULTRALYTICS_PLATFORM_URL"] = url

        def run(*args):
            command = [sys.executable, "-m", "ultralytics_platform.cli", *args]
            return subprocess.run(
                command,
                env=env,
                cwd=tmp_path,
                text=True,
                capture_output=True,
                timeout=120,
                check=False,
            )

        if workflow == "train":
            result = run("version")
            assert result.returncode == 0 and result.stdout.startswith(
                "ultralytics-platform "
            )
            assert (
                run(
                    "cloud", "train", "model=missing.pt", "data=ul://jane/datasets/d"
                ).returncode
                == 2
                and not requests
            )
            result = run(
                "cloud",
                "train",
                "model=ul://jane/p/m",
                "data=ul://jane/datasets/d",
                "epochs=3",
                "cache",
            )
            assert result.returncode == 0, result.stderr
            assert (
                "Download: ul cloud download model=ul://jane/cloud-training/run"
                in result.stdout
            )
            assert json.loads(requests[-1][2]) == {
                "modelId": "m1",
                "trainArgs": {
                    "model": "ul://jane/p/m",
                    "data": "ul://jane/datasets/d",
                    "epochs": 3,
                    "cache": "ram",
                },
            }
            return
        assert (
            run("cloud", "export", "model=missing.pt", "format=onnx").returncode == 2
            and not requests
        )
        assert (
            run("cloud", "export", "model=ul://jane/p/m", "format=invalid").returncode
            == 2
            and not requests
        )
        result = run(
            "cloud",
            "export",
            "model=ul://jane/p/m",
            "format=onnx",
            f"project={tmp_path / 'out'}",
            "plots",
        )
        assert result.returncode == 0, result.stderr
        assert "ignores local options: plots" in result.stderr
        assert (tmp_path / "out" / "m.onnx").read_bytes() == b"onnx bytes"
        assert json.loads(requests[-3][2]) == {"format": "onnx", "args": {}}
        before = len(requests)
        result = run("cloud", "download", "model=ul://jane/p/m")
        assert (
            result.returncode == 1
            and "without a downloadable checkpoint" in result.stderr
        )
        assert [r[1] for r in requests[before:]].count(
            f"{API}/models/jane/p/m/training"
        ) == 1


def test_auth_and_dataset_digest(tmp_path, monkeypatch):
    import zipfile

    from ultralytics_platform import _auth, cli

    xdg = tmp_path / "xdg" / "Ultralytics"
    xdg.mkdir(parents=True)
    (xdg / "settings.json").write_text(json.dumps({"api_key": "ul_xdg"}))
    monkeypatch.delenv("YOLO_CONFIG_DIR", raising=False)
    monkeypatch.setenv("XDG_CONFIG_HOME", str(xdg.parent))
    monkeypatch.setattr(_auth.sys, "platform", "linux")
    monkeypatch.setattr(
        _auth.Path, "home", lambda: (_ for _ in ()).throw(RuntimeError("no home"))
    )
    assert _auth.get_api_key() == "ul_xdg"
    monkeypatch.delenv("XDG_CONFIG_HOME")
    assert _auth.get_api_key() is None

    img, lbl = tmp_path / "0.jpg", tmp_path / "0.txt"
    img.write_bytes(b"\xff\xd8jpg")
    lbl.write_text("0 0.5 0.5 0.2 0.2\n")
    files, zip_out = (
        [(img, "images/train/0.jpg"), (lbl, "labels/train/0.txt")],
        tmp_path / "out.zip",
    )
    assert (
        cli.dataset_digest(files, zip_out)
        == cli.dataset_digest(files, None)
        == cli.dataset_digest(zip_out)
    )
    with zipfile.ZipFile(zip_out) as zf:
        assert zf.testzip() is None


def test_upload_multipart_and_checkpoint_reuse(tmp_path):
    if (
        importlib.util.find_spec("ultralytics") is None
    ):  # never import it here: that could reset the real settings
        pytest.skip("uploads require ultralytics")
    data, parts, completed, failed = b"0123456789", {}, [], []
    md5 = '"781e5e245d69b566979b86e28d23f2c7"'  # S3 and GCS send a single-PUT object's MD5 as its ETag

    def reply(handler, body):
        path = handler.path.partition("?")[0]
        if path.startswith("/part/"):
            if path == "/part/2" and not failed:  # one failure, retried
                failed.append(path)
                return 500, b""
            parts[int(path[6:])] = body
            return 200, b"", {"ETag": f'"etag-{path[6:]}"'}
        if path == "/file":
            return 206, b"0", {"ETag": md5}
        if path == f"{API}/upload/complete":
            completed.append(json.loads(body))
            return 200, {}
        return 200, {
            f"{API}/models/jane/p": {"models": [{"model": "m", "file": {"size": 10}}]},
            f"{API}/models/jane/p/m/files": {"files": [{"downloadUrl": f"{url}/file"}]},
            f"{API}/upload/signed-url": {
                "sessionId": "s1",
                "multipart": {
                    "uploadId": "u",
                    "partSize": 4,
                    "parts": [
                        {"partNumber": n, "url": f"{url}/part/{n}"} for n in (1, 2, 3)
                    ],
                },
            },
        }[path]

    script = (
        "import sys; from pathlib import Path; from ultralytics_platform import Platform; "
        "from ultralytics_platform.cli import upload_file, upload_model; "
        "client = Platform(base_url=sys.argv[1]); "
        "print(upload_model(client, Path('m.pt'), 'jane', 'p'), upload_file(client, Path('m.pt'), 'models', 'm1'))"
    )
    (tmp_path / "m.pt").write_bytes(data)
    with loopback(reply) as url:
        env = {
            **os.environ,
            "YOLO_CONFIG_DIR": str(tmp_path),
            "ULTRALYTICS_API_KEY": "key",
        }
        result = subprocess.run(
            [sys.executable, "-c", script, url],
            env=env,
            cwd=tmp_path,
            text=True,
            capture_output=True,
            timeout=60,
            check=False,
        )
    assert result.returncode == 0, result.stderr
    assert result.stdout.split()[-2:] == ["ul://jane/p/m", "s1"]
    assert b"".join(parts[n] for n in (1, 2, 3)) == data
    assert completed == [
        {
            "sessionId": "s1",
            "parts": [{"partNumber": n, "etag": f'"etag-{n}"'} for n in (1, 2, 3)],
        }
    ]
