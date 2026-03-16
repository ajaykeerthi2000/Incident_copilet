from sqlalchemy import text
from app.db.database import db_session
from app.core.logger import logger


def resolve_ci(sys_id: str):
    """
    Resolve ServiceNow cmdb_ci sys_id to CI name
    """

    sql = text("""
        SELECT ci_name
        FROM configuration_items
        WHERE sys_id = :sys_id
        LIMIT 1
    """)

    try:
        with db_session() as db:
            result = db.execute(sql, {"sys_id": sys_id}).fetchone()

            if result:
                ci_name = result._mapping["ci_name"]
                logger.info(f"Resolved CI: {sys_id} -> {ci_name}")
                return ci_name

            logger.warning(f"CI mapping not found for sys_id: {sys_id}")
            return None

    except Exception:
        logger.exception("Failed to resolve CI")
        return None