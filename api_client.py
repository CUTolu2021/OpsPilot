import requests


def fetch_json(url, params=None, headers=None):
    res = requests.get(url, params=params, headers=headers, timeout=10)
    res.raise_for_status()
    return res.json()
