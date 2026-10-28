import requests
import time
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

logger = logging.getLogger("opspilot.retry")

def simulate_request(attempt, fail_until=99):
    if attempt <= fail_until:
        response = requests.Response()
        response.status_code = 429
        response.headers["Retry-After"] = "1"

        raise requests.exceptions.HTTPError("Simulated rate limit", response=response)

    return {"status": "success", "message": "Data retrieved"}

max_attempts = 3
for i in range(1, max_attempts + 1):
    try:
        logger.info(f"Attempt {i} of {max_attempts}")
        res = simulate_request(i)
        if res["status"] == "success":
            logger.info("Request successful!")
        break

    except requests.exceptions.HTTPError as error:
        if (error.response.status_code == 429) and i < max_attempts:
            logger.warning(
                f"Rate limited. Retrying after {error.response.headers["Retry-After"]} second..."
            )
            time.sleep(int(error.response.headers["Retry-After"]))
        elif (error.response.status_code == 429) and i <= max_attempts:
            logger.warning("Rate limit encountered.")
            logger.error("Maximum attempts reached.")

        else:
            logger.error(
                f"Non 429 error occured with status code: {error.response.status_code}"
            )
            break