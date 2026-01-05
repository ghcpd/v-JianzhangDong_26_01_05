import yaml
import orjson

def parse_yaml(content: str) -> dict:
    return yaml.safe_load(content)

def parse_json(content: bytes) -> dict:
    return orjson.loads(content)
