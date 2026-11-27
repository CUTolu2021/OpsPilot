import json
from copy import deepcopy
from eval_cases import EVAL_CASES
from eval_batch import run_evaluation_batch
from eval_runner import save_eval_result, retry_failed_cases


def fake_analyzer(incident):
    if incident["service"] == "Teamwork":
        raise TimeoutError("Simulated timeout")

    return {
        "possible_cause": "Simulated cause",
        "recommended_action": "Simulated action",
        "evidence_needed": ["Simulated evidence"]
    }


def test_batch_processes_all_cases():
    attempted = []

    def tracking_analyzer(incident):
        attempted.append(incident["service"])
        return fake_analyzer(incident)

    batch = run_evaluation_batch(EVAL_CASES, tracking_analyzer)

    assert attempted == ["Make.com", "Teamwork", "GitHub"]
    assert len(batch["results"]) == 3
    assert [result["case_id"] for result in batch["results"]] == [
        case["id"] for case in EVAL_CASES
    ]


def test_batch_handles_failure():
    batch = run_evaluation_batch(EVAL_CASES, fake_analyzer)
    results = batch["results"]

    assert results[0]["review_status"] == "pending_review"
    assert results[1]["review_status"] == "analysis_failed"
    assert results[2]["review_status"] == "pending_review"

    assert results[0]["analysis"] is not None
    assert results[2]["analysis"] is not None
    assert results[1]["analysis"] is None
    assert results[1]["error"] == "TimeoutError"


def test_batch_summary():
    batch = run_evaluation_batch(EVAL_CASES, fake_analyzer)

    assert batch["summary"] == {
        "total_cases": 3,
        "completed": 2,
        "failed": 1,
        "pending_review": 2,
        "completion_rate": 66.67
    }


def test_empty_batch():
    batch = run_evaluation_batch([], fake_analyzer)

    assert batch["results"] == []
    assert batch["summary"] == {
        "total_cases": 0,
        "completed": 0,
        "failed": 0,
        "pending_review": 0,
        "completion_rate": 0.0
    }


def test_batch_persistence(tmp_path):
    batch = run_evaluation_batch(EVAL_CASES, fake_analyzer)
    filepath = tmp_path / "eval_batch.json"

    save_eval_result(batch, filepath)

    with open(filepath, "r", encoding="utf-8") as file:
        saved_batch = json.load(file)

    assert saved_batch == batch

def test_retry_failed_case_succeeds():
    calls = []

    def flaky_analyzer(incident):
        service = incident["service"]
        calls.append(service)

        if service == "Teamwork" and calls.count("Teamwork") == 1:
            raise TimeoutError("Simulated timeout")

        return {
            "possible_cause": "Simulated cause",
            "recommended_action": "Investigate the error",
            "evidence_needed": ["Execution logs"]
        }

    original = run_evaluation_batch(EVAL_CASES, flaky_analyzer)
    before_retry = deepcopy(original)

    assert original["summary"]["failed"] == 1

    updated = retry_failed_cases(original, flaky_analyzer)

    assert calls == ["Make.com", "Teamwork", "GitHub", "Teamwork"]

    assert updated["summary"] == {
        "total_cases": 3,
        "completed": 3,
        "failed": 0,
        "pending_review": 3,
        "completion_rate": 100.0
    }

    teamwork = updated["results"][1]

    assert teamwork["review_status"] == "pending_review"
    assert teamwork["analysis"] is not None
    assert "error" not in teamwork

    assert teamwork["attempt_history"] == [
        {
            "attempt": 1,
            "outcome": "failed",
            "error": "TimeoutError"
        },
        {
            "attempt": 2,
            "outcome": "completed"
        }
    ]

    assert original == before_retry
    assert updated["results"][0] == original["results"][0]
    assert updated["results"][2] == original["results"][2]

def test_retry_failed_case_fails_again():
    calls = []

    def tracking_analyzer(incident):
        calls.append(incident["service"])
        return fake_analyzer(incident)

    original = run_evaluation_batch(EVAL_CASES, tracking_analyzer)
    before_retry = deepcopy(original)

    updated = retry_failed_cases(original, tracking_analyzer)

    assert calls == ["Make.com", "Teamwork", "GitHub", "Teamwork"]

    assert updated["summary"] == {
        "total_cases": 3,
        "completed": 2,
        "failed": 1,
        "pending_review": 2,
        "completion_rate": 66.67
    }

    teamwork = updated["results"][1]

    assert teamwork["review_status"] == "analysis_failed"
    assert teamwork["analysis"] is None
    assert teamwork["error"] == "TimeoutError"

    assert teamwork["attempt_history"] == [
        {
            "attempt": 1,
            "outcome": "failed",
            "error": "TimeoutError"
        },
        {
            "attempt": 2,
            "outcome": "failed",
            "error": "TimeoutError"
        }
    ]

    assert original == before_retry
    assert updated["results"][0] == original["results"][0]
    assert updated["results"][2] == original["results"][2]