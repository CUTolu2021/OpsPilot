from eval_cases import EVAL_CASES
from eval_runner import evaluate_case,save_eval_result,collect_eval_runs
import json

def test_evaluate_case():
    case = EVAL_CASES[0]
    analysis = {
            "possible_cause": "The request rate may exceed the API limit.",
            "recommended_action": "Review API request frequency.",
            "evidence_needed": ["Request logs", "Rate-limit documentation"]
        }
    scores = {
            "relevance": 2,
            "actionability": 2,
            "evidence_awareness": 1,
            "uncertainty": 2
    }
    result = evaluate_case(case,analysis,scores)
    assert result["case_id"] == "rate_limit_001"
    assert result["total_score"] == 7
    assert result["passed"] is True
    assert result["analysis"] == analysis


def test_save_eval_result(tmp_path):
    result = {"total_score": 7, "passed": True}
    filepath = tmp_path / "eval_results.json"

    save_eval_result(result, filepath)

    with open(filepath, "r", encoding="utf-8") as file:
        saved_result = json.load(file)

    assert saved_result == result
