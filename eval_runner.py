from eval_cases import EVAL_CASES
from eval_scoring import calculate_eval_score, passes_evaluation
from copy import deepcopy
import json

def evaluate_case(case, analysis, scores):
    total = calculate_eval_score(scores)
    return {
            "case_id": case["id"],
            "expected_issue": case["expectations"]["likely_issue"],
            "analysis" : analysis,
            "scores": scores,
            "total_score": total,
            "passed": passes_evaluation(scores)
        }
if __name__ == "__main__":
    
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

def save_eval_result(result, filepath):
    data = result

    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)


def collect_eval_runs(cases, analyzer):
    results = []

    for case in cases:
        try:
            analysis = analyzer(case["incident"])

            result = {
                "case_id": case["id"],
                "expected_issue": case["expectations"]["likely_issue"],
                "analysis": analysis,
                "review_status": "pending_review",
                "incident": case["incident"],
                "attempt_history": [
                    {"attempt": 1, "outcome": "completed"}
                ]
            }

        except Exception as error:
            result = {
                "case_id": case["id"],
                "expected_issue": case["expectations"]["likely_issue"],
                "analysis": None,
                "review_status": "analysis_failed",
                "error": type(error).__name__,
                "incident": case["incident"],
                "attempt_history": [
                    {
                        "attempt": 1,
                        "outcome": "failed",
                        "error": type(error).__name__
                    }
                ]
            }

        results.append(result)

    return results

def summarize_eval_runs(results):
    total_cases = len(results)
    completed = 0
    failed = 0
    pending_review = 0

    for result in results:
        if result["review_status"] == "pending_review":
            completed += 1
            pending_review += 1
        elif result["review_status"] == "analysis_failed":
            failed += 1

    completion_rate = 0.0

    if total_cases > 0:
        completion_rate = round(
            (completed / total_cases) * 100, 2
        )

    return {
        "total_cases": total_cases,
        "completed": completed,
        "failed": failed,
        "pending_review": pending_review,
        "completion_rate": completion_rate
    }

def retry_failed_cases(batch, analyzer):
    updated_batch = deepcopy(batch)

    for result in updated_batch["results"]:
        if result["review_status"] != "analysis_failed":
            continue

        next_attempt = len(result["attempt_history"]) + 1

        try:
            analysis = analyzer(result["incident"])

            result["analysis"] = analysis
            result["review_status"] = "pending_review"
            result.pop("error", None)

            result["attempt_history"].append({
                "attempt": next_attempt,
                "outcome": "completed"
            })

        except Exception as error:
            result["analysis"] = None
            result["review_status"] = "analysis_failed"
            result["error"] = type(error).__name__

            result["attempt_history"].append({
                "attempt": next_attempt,
                "outcome": "failed",
                "error": type(error).__name__
            })

    updated_batch["summary"] = summarize_eval_runs(
        updated_batch["results"]
    )

    return updated_batch