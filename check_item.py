from app import validator
Item = validator.Item
i = Item(id=1, name='example', created_at='2024-01-01T10:00:00')
with open('item_out.txt', 'w', encoding='utf-8') as f:
    f.write('Item class: ' + repr(Item) + '\n')
    f.write('Instance repr: ' + repr(i) + '\n')
    f.write('dir: ' + str(dir(i)) + '\n')
    f.write('__dict__: ' + str(getattr(i,'__dict__', None)) + '\n')
    try:
        f.write('id attr: ' + str(i.id) + '\n')
    except Exception as e:
        f.write('id access error: ' + repr(e) + '\n')
