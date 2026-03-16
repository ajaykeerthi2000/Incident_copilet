from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from app.db.models import Incident
from app.core.logger import logger


def create_incident(db: Session, incident_data: dict):
    """
    Insert a new incident into the database.
    Prevent duplicates based on incident number.
    """

    try:
        number = incident_data.get("number")

        # Check if incident already exists
        existing_incident = (
            db.query(Incident)
            .filter(Incident.number == number)
            .first()
        )

        if existing_incident:
            logger.warning(f"Duplicate incident ignored: {number}")
            return existing_incident

        # Create incident object
        incident = Incident(
            number=incident_data.get("number"),
            short_description=incident_data.get("short_description"),
            description=incident_data.get("description"),
            category=incident_data.get("category"),
            priority=incident_data.get("priority"),
            cmdb_ci=incident_data.get("cmdb_ci"),
            state=incident_data.get("state"),
            opened_at=incident_data.get("opened_at"),
            resolved_at=incident_data.get("resolved_at"),
            sys_updated_on=incident_data.get("sys_updated_on"),
        )

        db.add(incident)
        db.commit()
        db.refresh(incident)

        logger.info(f"Incident stored successfully: {number}")

        return incident

    except SQLAlchemyError:
        db.rollback()
        logger.exception("Database error while inserting incident")
        raise