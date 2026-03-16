from sqlalchemy import text
from app.db.database import db_session


def analyze_logs(ci_name: str):

    sql = text("""
        SELECT log_level, log_message, timestamp
        FROM system_logs
        WHERE ci_name = :ci_name
        ORDER BY timestamp DESC
        LIMIT 10
    """)

    with db_session() as db:
        rows = db.execute(sql, {"ci_name": ci_name}).fetchall()

    return [dict(row._mapping) for row in rows]