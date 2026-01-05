from app.client import fetch_json

def test_http_client():
    data = fetch_json("https://httpbin.org/json")
    assert "slideshow" in data
