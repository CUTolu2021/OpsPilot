import requests
from retry_worker import run_with_retries
import logging

handlers = [
    logging.FileHandler("logs/retry.log", encoding="utf-8"),
    logging.StreamHandler()
]
logging.basicConfig(
    level=logging.INFO,
    datefmt="%Y-%m-%d %H:%M:%S",
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    handlers=handlers
)

def simulate_request(attempt, fail_until=0):
    if attempt <= fail_until:
        response = requests.Response()
        response.status_code = 429
        response.headers["Retry-After"] = "1"

        raise requests.exceptions.HTTPError("Simulated rate limit", response=response)

    return {"status": "success", "message": "Data retrieved"}
result = run_with_retries(simulate_request)
print(result)