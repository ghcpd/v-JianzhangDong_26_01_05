# Lightweight shim for orjson API using the standard json module
# Note: This provides basic loads/dumps behavior for convenience in environments
# where the orjson C/Rust extension is not available.

import json
from typing import Any

def loads(b: bytes | str) -> Any:
    if isinstance(b, bytes):
        return json.loads(b.decode('utf-8'))
    return json.loads(b)

def dumps(obj: Any) -> bytes:
    return json.dumps(obj, separators=(',', ':'), ensure_ascii=False).encode('utf-8')
