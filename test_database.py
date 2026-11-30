
import sqlite3
from copy import deepcopy

import pytest

from eval_cases import EVAL_CASES
from eval_batch import run_evaluation_batch
from database import init_db, save_batch, load_batch
from eval_runner import retry_failed_cases


def fake_analyzer(incident):
    if incident["service"] == "Teamwork":
        raise TimeoutError("Simulated timeout")

    return {
        "possible_cause": "Simulated cause",
        "recommended_action": "Investigate the error",
        "evidence_needed": ["Execution logs"]
    }


def test_batch_survives_database_reload(tmp_path):
    db_path = tmp_path / "opspilot.db"

    init_db(db_path)

    original = run_evaluation_batch(
        EVAL_CASES,
        fake_analyzer
    )

    save_batch(db_path, "batch-001", original)

    # load_batch opens the database again
    recovered = load_batch(db_path, "batch-001")

    assert recovered["results"] == original["results"]
    assert recovered["summary"] == original["summary"]


def test_reload_preserves_retry_history_and_case_order(tmp_path):
    db_path = tmp_path / "opspilot.db"
    init_db(db_path)
    original = run_evaluation_batch(list(reversed(EVAL_CASES)), fake_analyzer)

    def recovered_analyzer(incident):
        return {
            "possible_cause": "Temporary failure",
            "recommended_action": "Review execution logs",
            "evidence_needed": ["Execution logs"],
        }

    updated = retry_failed_cases(original, recovered_analyzer)
    save_batch(db_path, "retried", updated)
    assert load_batch(db_path, "retried") == updated


def test_duplicate_batch_does_not_overwrite_saved_work(tmp_path):
    db_path = tmp_path / "opspilot.db"
    init_db(db_path)
    original = run_evaluation_batch(EVAL_CASES, fake_analyzer)
    save_batch(db_path, "batch-001", original)

    with pytest.raises(sqlite3.IntegrityError):
        save_batch(db_path, "batch-001", run_evaluation_batch([], fake_analyzer))

    assert load_batch(db_path, "batch-001") == original


def test_failed_save_rolls_back_only_the_new_batch(tmp_path):
    db_path = tmp_path / "opspilot.db"
    init_db(db_path)
    original = run_evaluation_batch(EVAL_CASES, fake_analyzer)
    save_batch(db_path, "already-saved", original)

    broken = deepcopy(original)
    # Repeating an attempt number breaks the primary-key rule midway through saving.
    history = broken["results"][1]["attempt_history"]
    history.append(deepcopy(history[0]))

    with pytest.raises(sqlite3.IntegrityError):
        save_batch(db_path, "broken", broken)

    assert load_batch(db_path, "already-saved") == original
    with pytest.raises(KeyError):
        load_batch(db_path, "broken")

    # The failed save left no conflicting results or attempts behind.
    save_batch(db_path, "broken", original)
    assert load_batch(db_path, "broken") == original


def test_empty_batch_survives_reload(tmp_path):
    db_path = tmp_path / "opspilot.db"
    init_db(db_path)
    original = run_evaluation_batch([], fake_analyzer)
    save_batch(db_path, "empty", original)
    assert load_batch(db_path, "empty") == original


def test_init_works_from_another_directory(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    db_path = tmp_path / "opspilot.db"
    init_db(db_path)
    init_db(db_path)
    with pytest.raises(KeyError):
        load_batch(db_path, "missing")
