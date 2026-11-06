from eval_cases import EVAL_CASES
from eval_scoring import calculate_eval_score, passes_evaluation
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