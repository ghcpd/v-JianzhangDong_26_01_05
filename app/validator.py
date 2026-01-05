from datetime import datetime

# Use pydantic BaseModel when available, otherwise fall back to a lightweight
# compatibility implementation so attribute access works reliably across
# Python versions and test environments.
try:
    from pydantic import BaseModel
except Exception:
    class BaseModel:
        def __init__(self, **data):
            for k, v in data.items():
                setattr(self, k, v)
        def dict(self):
            return dict(getattr(self, '__dict__', {}))

class Item(BaseModel):
    id: int
    name: str
    created_at: datetime
