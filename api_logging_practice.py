import logging
import requests
from api_client import fetch_json

handlers = [
    logging.FileHandler("logs/api.log", encoding="utf-8"),
    logging.StreamHandler(),
]

logging.basicConfig(
    level=logging.INFO,
    datefmt="%Y-%m-%d %H:%M:%S",
    format="%(asctime)s | %(name)s | %(levelname)s | %(message)s",
    handlers=handlers,
)

logger = logging.getLogger("opspilot.api")
URL = "https://api.github.com/repos/python/cpython7654321"

try:
    logger.info("Sending Request..")
    repository = fetch_json(URL)
    if repository:
        logger.info("Repository data retrieved")
        print("-", repository["full_name"])

except requests.exceptions.HTTPError as error:
    logger.error(f"HTTP request failed: {error.response.status_code}")
except requests.exceptions.Timeout as error:
    logger.error("API request timed out")
except requests.exceptions.ConnectionError as error:
    logger.error("API connection failed")
except requests.exceptions.RequestException:
    logger.error("Network request failed")
