"""Minimal `orjson` shim for environments where `orjson` binary is unavailable.

Provides `loads` (bytes->object) and `dumps` (object->bytes) with behavior
sufficient for the project's simple JSON use in tests. NOT a full replacement
for `orjson` performance/feature set — intended for CI reproducibility.
"""
from __future__ import annotations
import json
from typing import Any


def loads(b: bytes | str) -> Any:
    if isinstance(b, bytes):
        return json.loads(b.decode("utf-8"))
    return json.loads(b)


def dumps(obj: Any) -> bytes:
    return json.dumps(obj, separators=(",", ":")).encode("utf-8")
