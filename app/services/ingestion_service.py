from app.connectors.servicenow_connector import ServiceNowConnector
from app.services.incident_service import create_incident
from app.db.database import db_session
from app.utils.servicenow_normalizer import normalize_incident
from app.core.logger import logger


def ingest_incidents():
    """
    Fetch incidents from ServiceNow and store them in the database
    """

    connector = ServiceNowConnector()

    records = connector.fetch_incidents()

    logger.info(f"Processing {len(records)} incidents")

    with db_session() as db:

        for record in records:

            try:
                incident_data = normalize_incident(record)

                create_incident(db, incident_data)

            except Exception:
                logger.exception("Failed to process incident record")