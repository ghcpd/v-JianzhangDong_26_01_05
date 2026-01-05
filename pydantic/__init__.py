from datetime import datetime
from typing import Any

class BaseModel:
    def __init__(self, **data: Any):
        # Simple construction: parse created_at strings to datetime when applicable
        for name, value in data.items():
            if name.endswith("created_at") and isinstance(value, str):
                try:
                    value = datetime.fromisoformat(value)
                except Exception:
                    pass
            try:
                object.__setattr__(self, name, value)
            except Exception:
                pass
    def dict(self):
        return dict(getattr(self, '__dict__', {}))
    def __repr__(self):
        return f"{self.__class__.__name__}({self.__dict__})"

__all__ = ['BaseModel']
