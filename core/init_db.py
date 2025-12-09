from core.db import run_query

DDL = """
CREATE TABLE IF NOT EXISTS raw_data (
    id SERIAL PRIMARY KEY,
    source TEXT,
    text TEXT,
    created_at TIMESTAMP
);

CREATE TABLE IF NOT EXISTS unified_data (
    id SERIAL PRIMARY KEY,
    source TEXT,
    text TEXT,
    created_at TIMESTAMP,
    UNIQUE (source, text)
);
"""

def init_db():
    run_query(DDL)
    print("✅ DB tables ensured (raw_data, unified_data)")
