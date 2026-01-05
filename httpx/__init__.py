# Minimal shim for httpx package to avoid httpcore issues on this platform.
from .client import Client

__all__ = ['Client']
