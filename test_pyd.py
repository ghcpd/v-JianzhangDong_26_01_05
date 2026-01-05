with open('pyd_out.txt', 'w') as f:
    try:
        from pydantic import BaseModel
        class Item(BaseModel):
            id: int
            name: str
            created_at: str
        i = Item(id=1, name='x', created_at='2024-01-01T10:00:00')
        f.write('Item type: ' + str(type(i)) + '\n')
        f.write('has id: ' + str(hasattr(i, 'id')) + '\n')
        try:
            f.write('i.dict: ' + str(i.dict()) + '\n')
        except Exception as e:
            f.write('dict error: ' + repr(e) + '\n')
    except Exception as e:
        f.write('exception: ' + repr(e) + '\n')
