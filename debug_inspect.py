import sys
print('sys.path[0]=', sys.path[0])
print('pydantic in sys.modules before import:', 'pydantic' in sys.modules)
try:
    import pydantic
    print('pydantic module file:', getattr(pydantic, '__file__', None))
    print('pydantic.BaseModel:', getattr(pydantic, 'BaseModel', None))
except Exception as e:
    print('pydantic import error:', e)

import app.validator
print('app.validator.Item:', app.validator.Item)
item = app.validator.Item(id=1, name='example', created_at='2024-01-01T10:00:00')
print('item type:', type(item))
print('dir(item):', dir(item))
print("hasattr(item,'id'):", hasattr(item, 'id'))
print('item.__dict__:', getattr(item, '__dict__', None))
print('has dict():', hasattr(item, 'dict'))
if hasattr(item,'dict'):
    try:
        print('item.dict() =>', item.dict())
    except Exception as e:
        print('item.dict() error:', e)
print('repr:', repr(item))
