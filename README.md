# OpsPilot

OpsPilot is a Python project for investigating automation incidents. It collects structured analyses, keeps a failed incident from stopping the rest of a batch, and records which results still need human review.

I am building it around errors such as Make.com rate limits, Teamwork authentication failures, and unavailable APIs. The current implementation includes an offline evaluation pipeline, selective retries with attempt history, JSON export, SQLite persistence, and an optional OpenRouter analysis function.

[Project case study](https://www.toluomoniyi.com/work/opspilot) · [Automation portfolio](https://www.toluomoniyi.com/automation)

## Try the offline demo

Use Python 3.11 or newer. From the repository root:

```bash
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Or on macOS / Linux:

```bash
source .venv/bin/activate
```

Then install dependencies and run:

```bash
python -m pip install -r requirements.txt
python -m pytest -q
python eval_batch.py
```

The default demo uses a fake analyzer and makes zero model requests. It deliberately raises a timeout for the Teamwork case, then continues to the GitHub case.

Expected summary:

```json
{
  "total_cases": 3,
  "completed": 2,
  "failed": 1,
  "pending_review": 2,
  "completion_rate": 66.67
}
```

The full batch is written to `eval_batch.json`. The two completed analyses await human review. Completion rate measures successful processing; quality is assessed separately by a reviewer.

## How the pipeline works

```mermaid
flowchart TD
    A[Incident cases] --> B[Call supplied analyzer]
    B --> C{Analysis returned?}
    C -->|Yes| D[Pending human review]
    C -->|Exception| E[Failure type recorded]
    D --> F[Continue to next incident]
    E --> F
    F --> G[Batch summary and attempt history]
    G --> H[JSON export or SQLite save]
    G --> I[Retry failed cases]
    I --> B
```

- `collect_eval_runs()` attempts every case and stores one result per case. Failures record the exception type.
- `retry_failed_cases()` copies the batch, retries failed results, appends attempt history, and recalculates the summary.
- `validate_ai_analysis()` checks the shape of the model's response before it can be returned.
- `save_batch()` writes the batch, case results, and attempts in one SQLite transaction. `load_batch()` rebuilds them in their original order.
- Human evaluation scores relevance, actionability, evidence awareness, and uncertainty from 0 to 2. Passing requires at least 6/8, with nonzero relevance and uncertainty scores.

## Retry and save a batch

Run this Python example from the repository root:

```python
from uuid import uuid4
from database import init_db, save_batch, load_batch
from eval_batch import run_evaluation_batch, fake_analyzer
from eval_cases import EVAL_CASES
from eval_runner import retry_failed_cases

batch = run_evaluation_batch(EVAL_CASES, fake_analyzer)

def recovered_analyzer(incident):
    return {
        "possible_cause": "Simulated recovery",
        "recommended_action": "Review the supplied incident context",
        "evidence_needed": ["Relevant response headers"],
    }

retried = retry_failed_cases(batch, recovered_analyzer)
db_path = "opspilot.db"
batch_id = str(uuid4())

init_db(db_path)
save_batch(db_path, batch_id, retried)
assert load_batch(db_path, batch_id) == retried
print(retried["summary"])
```

Batch IDs must be unique. Reusing an ID raises `sqlite3.IntegrityError`. A failed save rolls back the new batch and preserves previously committed batches.

## Optional live AI analysis

The offline pipeline and tests work with the base requirements. To use `ai_worker.py`, install the additional SDK:

```bash
python -m pip install openrouter==1.3.106
```

Set `OPENROUTER_API_KEY` in your shell or in a local `.env` file. The key is loaded through python-dotenv. Keep it out of Git.

```python
from ai_worker import analyze_incident
from eval_batch import run_evaluation_batch
from eval_cases import EVAL_CASES

batch = run_evaluation_batch(EVAL_CASES, analyze_incident)
print(batch["summary"])
```

This example sends the supplied incident content to OpenRouter and makes billable model requests. Check the model identifier in `ai_worker.py` against the models available to your account before running it.

The returned fields are `possible_cause`, `recommended_action`, and `evidence_needed`. The system prompt asks for hypotheses grounded in supplied context and requests troubleshooting steps for a human to assess.

## Tests and evidence

The current suite has **37 tests**, verified on December 1, 2026:

| Area | Behaviors covered |
| --- | --- |
| Batch processing | Case order, failure isolation, empty input, summaries, JSON round trips |
| Selective retries | Failed-case selection, attempt history, successful recovery, repeated failure, original batch preserved |
| SQLite | Saved-batch reload, case order, retry history, duplicate IDs, missing IDs, transaction rollback |
| Analysis and scoring | Response validation, required criteria, score boundaries, evaluation gates |
| API helpers | HTTP errors, request options, pagination, 429 retry handling with mocked waiting |

```bash
python -m pytest -q
```

These tests use simulated responses and local temporary storage. Live model response quality still needs human grading with the evaluation rubric.

## Code map

| File | Responsibility |
| --- | --- |
| `eval_cases.py` | Three synthetic incidents and evaluation expectations |
| `eval_batch.py` | Offline entry point and batch assembly |
| `eval_runner.py` | Collection, summary, JSON saving, selective retries |
| `ai_worker.py` / `ai_validation.py` | OpenRouter request, prompts, structured-response validation |
| `eval_scoring.py` | Human scoring rubric and passing rules |
| `database.py` / `schema.sql` | SQLite persistence and ordered reload |
| `api_client.py` | JSON HTTP requests with a timeout |
| `retry_worker.py` / `pagination_worker.py` | Independently tested request helpers |
| `main.py` / `reporting.py` | Basic reporting over local incident fixtures |

The files ending in `_practice.py` and `day10_practice.py` capture earlier exercises. Start with `eval_batch.py` for the current workflow.

## Current scope and next steps

SQLite currently saves a completed batch as one transaction. Per-incident checkpoints, recovery of interrupted workers, and scheduled background processing are the next stages. The pagination and HTTP retry helpers are tested separately and have yet to be connected into a continuously running incident collector.

Fixes are proposed for review. Applying changes to a connected automation is outside the current workflow.
