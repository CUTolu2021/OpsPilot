import json

from eval_cases import EVAL_CASES
from eval_batch import run_evaluation_batch
from eval_runner import save_eval_result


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