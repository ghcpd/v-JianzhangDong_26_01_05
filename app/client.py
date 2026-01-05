import requests
from loguru import logger

def fetch_json(url: str) -> dict:
    logger.info(f"Fetching data from {url}")
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    return response.json()
