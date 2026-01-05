def safe_print(f, *args):
    f.write(' '.join(str(a) for a in args) + '\n')

with open('debug_inspect.out', 'w', encoding='utf-8') as f:
    try:
        import sys
        safe_print(f, 'sys.path[0]=', sys.path[0])
        safe_print(f, 'pydantic in sys.modules before import:', 'pydantic' in sys.modules)
        try:
            import pydantic
            safe_print(f, 'pydantic module file:', getattr(pydantic, '__file__', None))
            safe_print(f, 'pydantic.BaseModel:', getattr(pydantic, 'BaseModel', None))
        except Exception as e:
            safe_print(f, 'pydantic import error:', repr(e))

        import app.validator
        safe_print(f, 'app.validator.Item:', app.validator.Item)
        item = app.validator.Item(id=1, name='example', created_at='2024-01-01T10:00:00')
        safe_print(f, 'item type:', type(item))
        safe_print(f, "dir(item):", dir(item))
        safe_print(f, "hasattr(item,'id'):", hasattr(item, 'id'))
        safe_print(f, 'item.__dict__:', getattr(item, '__dict__', None))
        safe_print(f, 'has dict():', hasattr(item, 'dict'))
        if hasattr(item, 'dict'):
            try:
                safe_print(f, 'item.dict() =>', item.dict())
            except Exception as e:
                safe_print(f, 'item.dict() error:', repr(e))
        safe_print(f, 'repr:', repr(item))
    except Exception as e:
        safe_print(f, 'inspector failed:', repr(e))
