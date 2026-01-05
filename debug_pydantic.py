from app.validator import Item
item = Item(id=1,name='example',created_at='2024-01-01T10:00:00')
print('has id attr:', hasattr(item,'id'))
print('repr:', repr(item))
print('dict:', item.dict())
print('type:', type(item))
