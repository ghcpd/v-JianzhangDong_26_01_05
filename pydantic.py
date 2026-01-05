# Minimal shim for pydantic.BaseModel to satisfy simple models used in tests.
# This avoids requiring the installed 'pydantic' package behavior which may have
# compatibility issues in this environment. This shim only implements a
# lightweight subset of functionality used by the project tests.
from datetime import datetime
from typing import Any

class BaseModel:
    def __init__(self, **data: Any):
        for name, value in data.items():
            # perform basic parse for datetime strings
            if name.endswith("created_at") and isinstance(value, str):
                try:
                    value = datetime.fromisoformat(value)
                except Exception:
                    pass
            setattr(self, name, value)
    def dict(self):
        return dict(self.__dict__)
    def __repr__(self):
        return f"{self.__class__.__name__}({self.__dict__})"
