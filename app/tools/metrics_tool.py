from sqlalchemy import text
from app.db.database import db_session


def get_metrics(ci_name: str):

    sql = text("""
        SELECT cpu_usage, memory_usage, db_connections, error_rate
        FROM system_metrics
        WHERE ci_name = :ci_name
        ORDER BY timestamp DESC
        LIMIT 1
    """)

    with db_session() as db:
        row = db.execute(sql, {"ci_name": ci_name}).fetchone()

    return dict(row._mapping) if row else {}