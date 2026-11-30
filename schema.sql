
CREATE TABLE IF NOT EXISTS batches (
    batch_id TEXT PRIMARY KEY,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS case_results (
    batch_id TEXT NOT NULL,
    case_id TEXT NOT NULL,
    case_position INTEGER NOT NULL,
    incident_json TEXT NOT NULL,
    expected_issue TEXT NOT NULL,
    analysis_json TEXT,
    status TEXT NOT NULL DEFAULT 'pending',
    error_type TEXT,

    PRIMARY KEY (batch_id, case_id),

    FOREIGN KEY (batch_id)
        REFERENCES batches(batch_id)
);

CREATE TABLE IF NOT EXISTS attempts (
    batch_id TEXT NOT NULL,
    case_id TEXT NOT NULL,
    attempt_no INTEGER NOT NULL,
    outcome TEXT NOT NULL,
    error_type TEXT,
    started_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    finished_at TEXT,

    PRIMARY KEY (batch_id, case_id, attempt_no),

    FOREIGN KEY (batch_id, case_id)
        REFERENCES case_results(batch_id, case_id)
);
