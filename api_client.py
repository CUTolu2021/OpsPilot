import requests

def fetch_json(url):
    res = requests.get(url, timeout=10)
    res.raise_for_status()
    return res.json()
