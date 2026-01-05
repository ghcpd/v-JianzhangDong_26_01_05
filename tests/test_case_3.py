from app.parser import parse_yaml

def test_yaml_parsing():
    content = """
    name: test
    value: 123
    """
    result = parse_yaml(content)
    assert result["value"] == 123
