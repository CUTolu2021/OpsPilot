from retry_worker import run_with_retries
import requests


def test_retry_succeeds_after_rate_limits(monkeypatch):
    attempts, recorded_delays = [], []

    def fake_attempt(attempt, fail_until=2):
        attempts.append(attempt)
        if attempt <= fail_until:
            response = requests.Response()
            response.status_code = 429
            response.headers["Retry-After"] = "1"

            raise requests.exceptions.HTTPError(
                "Simulated rate limit", response=response
            )

        return {"status": "success", "message": "Data retrieved"}

    def fake_sleep(seconds):
        recorded_delays.append(seconds)

    monkeypatch.setattr("retry_worker.time.sleep", fake_sleep)

    result = run_with_retries(fake_attempt)

    assert attempts == [1, 2, 3]
    assert recorded_delays == [1, 1]
    assert result["status"] == "success"
