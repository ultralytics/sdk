# Ultralytics 🚀 AGPL-3.0 License - https://ultralytics.com/license
"""Response hook for Platform and AsyncPlatform: wake a local On Premise worker after creating its job."""

from __future__ import annotations

from contextlib import suppress
from http.client import HTTPConnection, HTTPException
from typing import Any
from urllib.parse import urlsplit

import requests


def response_hook(response: requests.Response, **_: Any) -> None:
    """Wake the local worker for a created ingest or training job; never raises.

    Responses don't say where a job runs.
    """
    url = urlsplit(response.request.url)
    if (
        response.status_code < 300
        and response.request.method == "POST"
        and url.path.endswith(("/ingest", "/training/start"))
    ):
        with suppress(OSError, HTTPException):
            connection = HTTPConnection("127.0.0.1", 8765, timeout=0.5)
            # Workers accept only their Platform's origin; reading headers only keeps a dripping listener from blocking
            connection.request("GET", "/wake", headers={"Origin": f"{url.scheme}://{url.netloc}"})
            connection.getresponse()
            connection.close()
