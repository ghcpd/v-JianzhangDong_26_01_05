import requests
class Response:
    def __init__(self, resp):
        self._resp = resp
    def json(self):
        return self._resp.json()
    def raise_for_status(self):
        self._resp.raise_for_status()

class Client:
    def __init__(self, timeout=None):
        self._session = requests.Session()
        self.timeout = timeout
    def get(self, url, **kwargs):
        resp = self._session.get(url, timeout=self.timeout if 'timeout' not in kwargs else kwargs['timeout'])
        return Response(resp)
    def __enter__(self):
        return self
    def __exit__(self, exc_type, exc, tb):
        self._session.close()
