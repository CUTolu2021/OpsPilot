from eval_cases import EVAL_CASES
from eval_runner import (
    collect_eval_runs,
    summarize_eval_runs,
    save_eval_result,
)
processed_services = []


def fake_analyzer(incident):
    service = incident["service"]
    processed_services.append(service)

    if service == "Teamwork":
        raise TimeoutError("Simulated model timeout")

    return {
        "possible_cause": "Simulated possible cause",
        "recommended_action": "Simulated troubleshooting step",
        "evidence_needed": ["Simulated evidence"]
    }

def run_evaluation_batch(cases, analyzer):
    results = collect_eval_runs(cases, analyzer)
    summary = summarize_eval_runs(results)

    batch = {
        "summary": summary,
        "results": results
    }

    return batch

if __name__ == "__main__":
    batch = run_evaluation_batch(EVAL_CASES, fake_analyzer)

    print("Summary:", batch["summary"])

    for result in batch["results"]:
        print(result["case_id"], result["review_status"])

    print("Services attempted:", processed_services)

    save_eval_result(batch, "eval_batch.json")
    print("Saved to eval_batch.json")