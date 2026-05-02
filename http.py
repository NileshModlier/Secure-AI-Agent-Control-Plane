
import requests

def http_get(url: str):
    r = requests.get(url, timeout=3)
    r.raise_for_status()
    return r.text[:5000]
