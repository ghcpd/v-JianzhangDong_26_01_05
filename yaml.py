"""Minimal `yaml` shim for CI/testing on platforms where PyYAML wheel is unavailable.

This implements a tiny, safe `safe_load` sufficient for the project's simple
YAML usage in `tests/` (simple mappings, scalars). It is NOT a full YAML
implementation and should be replaced with `PyYAML` for production workloads.
"""
from __future__ import annotations
from typing import Any


def _parse_scalar(s: str) -> Any:
    s = s.strip()
    if s == "":
        return None
    # booleans
    if s.lower() in ("true", "yes", "on"):
        return True
    if s.lower() in ("false", "no", "off"):
        return False
    # integers
    try:
        return int(s)
    except Exception:
        pass
    # floats
    try:
        return float(s)
    except Exception:
        pass
    # unquoted string
    if (s.startswith('"') and s.endswith('"')) or (s.startswith("'") and s.endswith("'")):
        return s[1:-1]
    return s


def safe_load(content: str) -> dict:
    """Very small parser that handles simple YAML mappings used in unit tests.

    Example handled input:
      name: test
      value: 123
    """
    out: dict[str, Any] = {}
    for raw in content.splitlines():
        line = raw.strip()
        if not line or line.startswith('#'):
            continue
        if ':' not in line:
            # unsupported - ignore
            continue
        key, val = line.split(':', 1)
        out[key.strip()] = _parse_scalar(val)
    return out


# provide a minimal API parity
load = safe_load
full_load = safe_load
