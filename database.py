import sqlite3
import json
from contextlib import closing
from pathlib import Path

from eval_runner import summarize_eval_runs


def init_db(db_path):
    # Find the schema beside this file, even when Python starts elsewhere.
    schema = Path(__file__).with_name("schema.sql").read_text(encoding="utf-8")

    with closing(sqlite3.connect(db_path)) as conn:
        conn.execute("PRAGMA foreign_keys = ON")
        conn.executescript(schema)


def save_batch(db_path, batch_id, batch):
    """Save a new batch; duplicate IDs raise sqlite3.IntegrityError."""
    with closing(sqlite3.connect(db_path)) as conn:
        conn.execute("PRAGMA foreign_keys = ON")
        # Commit all these inserts together, or roll them all back on error.
        with conn:
            conn.execute("INSERT INTO batches (batch_id) VALUES (?)", (batch_id,))
            for position, result in enumerate(batch["results"]):
                analysis = result["analysis"]
                conn.execute(
                    """INSERT INTO case_results (
                        batch_id, case_id, case_position, incident_json,
                        expected_issue, analysis_json, status, error_type
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                    (
                        batch_id, result["case_id"], position,
                        json.dumps(result["incident"]), result["expected_issue"],
                        json.dumps(analysis) if analysis is not None else None,
                        result["review_status"], result.get("error"),
                    ),
                )
                for attempt in result["attempt_history"]:
                    # Historical execution times are unknown in this first version.
                    conn.execute(
                        """INSERT INTO attempts (
                            batch_id, case_id, attempt_no, outcome, error_type
                        ) VALUES (?, ?, ?, ?, ?)""",
                        (
                            batch_id, result["case_id"], attempt["attempt"],
                            attempt["outcome"], attempt.get("error"),
                        ),
                    )


def load_batch(db_path, batch_id):
    """Rebuild a saved batch; raise KeyError if its ID does not exist."""
    with closing(sqlite3.connect(db_path)) as conn:
        conn.execute("PRAGMA foreign_keys = ON")
        conn.row_factory = sqlite3.Row
        # Read the related tables from one consistent database snapshot.
        with conn:
            conn.execute("BEGIN")
            exists = conn.execute(
                "SELECT batch_id FROM batches WHERE batch_id = ?", (batch_id,)
            ).fetchone()
            if exists is None:
                raise KeyError(batch_id)

            rows = conn.execute(
                """SELECT * FROM case_results WHERE batch_id = ?
                   ORDER BY case_position""", (batch_id,)
            ).fetchall()
            results = []
            for row in rows:
                result = {
                    "case_id": row["case_id"],
                    "expected_issue": row["expected_issue"],
                    "incident": json.loads(row["incident_json"]),
                    "analysis": (
                        json.loads(row["analysis_json"])
                        if row["analysis_json"] is not None else None
                    ),
                    "review_status": row["status"],
                    "attempt_history": [],
                }
                if row["error_type"] is not None:
                    result["error"] = row["error_type"]

                attempts = conn.execute(
                    """SELECT attempt_no, outcome, error_type FROM attempts
                       WHERE batch_id = ? AND case_id = ? ORDER BY attempt_no""",
                    (batch_id, row["case_id"]),
                ).fetchall()
                for saved_attempt in attempts:
                    attempt = {
                        "attempt": saved_attempt["attempt_no"],
                        "outcome": saved_attempt["outcome"],
                    }
                    if saved_attempt["error_type"] is not None:
                        attempt["error"] = saved_attempt["error_type"]
                    result["attempt_history"].append(attempt)
                results.append(result)

    return {"summary": summarize_eval_runs(results), "results": results}
