import logging
import requests
import time

logger = logging.getLogger("opspilot.retry")


def run_with_retries(request_func, max_attempts=3):
    for attempt in range(1, max_attempts + 1):
        logger.info(f"Attempt {attempt} of {max_attempts}")

        try:
            result = request_func(attempt)

            if result["status"] == "success":
                logger.info("Request successful!")
                return result

            logger.error("Request returned an unsuccessful result")
            return None

        except requests.exceptions.HTTPError as error:
            status = (
                error.response.status_code
                if error.response is not None
                else None
            )

            if status != 429:
                logger.error(f"Non-retryable HTTP error: {status}")
                return None

            if attempt == max_attempts:
                logger.error("Maximum attempts reached.")
                return None

            delay = int(error.response.headers.get("Retry-After", "1"))

            logger.warning(f"Rate limited. Retrying after {delay} seconds...")
            time.sleep(delay)

    return None