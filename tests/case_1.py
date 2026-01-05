from app.validator import Item

def test_pydantic_model():
    item = Item(
        id=1,
        name="example",
        created_at="2024-01-01T10:00:00"
    )
    assert item.id == 1
