"""Optional Neon sync for the Kuwait deployment.

Requires psycopg2 (not a hard dependency). Reads DATABASE_URL from env.
"""
import json
import os
import sys

try:
    import psycopg2
    HAS_PSYCOPG = True
except Exception:
    HAS_PSYCOPG = False

sys.path.insert(0, os.path.dirname(__file__))
from demo_server import build_summary


def sync(database_url=None, data_path=None):
    if not HAS_PSYCOPG:
        raise RuntimeError("psycopg2 not installed")
    url = database_url or os.environ.get("DATABASE_URL")
    if not url:
        raise RuntimeError("DATABASE_URL not set")
    summary = build_summary(data_path)
    conn = psycopg2.connect(url)
    cur = conn.cursor()
    cur.execute(
        "CREATE TABLE IF NOT EXISTS deployment_runs ("
        "id SERIAL PRIMARY KEY, deployment TEXT, run_at TIMESTAMPTZ DEFAULT now(), "
        "payload JSONB)"
    )
    cur.execute(
        "INSERT INTO deployment_runs (deployment, payload) VALUES (%s, %s) RETURNING id, run_at",
        ("kuwait-site-engineering", json.dumps(summary)),
    )
    rid, run_at = cur.fetchone()
    conn.commit()
    cur.execute("SELECT payload FROM deployment_runs WHERE id=%s", (rid,))
    row = cur.fetchone()
    cur.close()
    conn.close()
    return {"id": rid, "run_at": str(run_at), "rows_in_payload": summary["rows"]}


if __name__ == "__main__":
    r = sync()
    print(json.dumps(r))
