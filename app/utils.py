from dateutil.parser import parse
from rich.console import Console

console = Console()

def pretty_print(data):
    console.print(data)

def parse_time(value: str):
    return parse(value)
