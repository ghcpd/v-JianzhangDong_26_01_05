import yaml

def parse_yaml(content: str) -> dict:
    return yaml.safe_load(content)

def parse_json(content: bytes) -> dict:
    # orjson not available, use json
    import json
    return json.loads(content)
