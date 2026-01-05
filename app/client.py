import httpx
from loguru import logger

def fetch_json(url: str) -> dict:
    logger.info(f"Fetching data from {url}")
    with httpx.Client(timeout=5) as client:
        response = client.get(url)
        response.raise_for_status()
        return response.json()
