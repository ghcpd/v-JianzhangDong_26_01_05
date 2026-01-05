"""Minimal `httpx` shim for the project's synchronous client usage.

This provides a subset of the `httpx.Client` API used in `app.client` by
delegating to `requests`. Intended for testing/CI reproducibility; replace
with upstream `httpx` in production if needed.
"""
from __future__ import annotations
import requests
from dataclasses import dataclass
from typing import Any


@dataclass
class SimpleResponse:
    resp: requests.Response

    def raise_for_status(self) -> None:
        self.resp.raise_for_status()

    def json(self) -> Any:
        return self.resp.json()


class Client:
    def __init__(self, timeout: float | None = None):
        self._timeout = timeout

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return False

    def get(self, url: str, **kwargs) -> SimpleResponse:
        to = kwargs.pop("timeout", self._timeout)
        r = requests.get(url, timeout=to, **kwargs)
        return SimpleResponse(r)


