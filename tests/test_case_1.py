from app.validator import Item
from datetime import datetime

def test_pydantic_model():
    item = Item(
        id=1,
        name="example",
        created_at=datetime(2024, 1, 1, 10, 0, 0)
    )
    assert item.id == 1
