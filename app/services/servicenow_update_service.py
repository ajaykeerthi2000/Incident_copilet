import requests

from app.core.config import settings
from app.core.logger import logger


def update_work_notes(incident_number, work_notes):
    """
    Update ServiceNow incident work notes
    """

    url = f"{settings.SERVICENOW_INSTANCE}/api/now/table/incident"

    query = f"number={incident_number}"

    try:

        # Find incident sys_id
        response = requests.get(
            url,
            auth=(settings.SERVICENOW_USER, settings.SERVICENOW_PASSWORD),
            params={"sysparm_query": query}
        )

        response.raise_for_status()

        result = response.json()["result"]

        if not result:
            logger.error(f"Incident {incident_number} not found in ServiceNow")
            return

        sys_id = result[0]["sys_id"]

        update_url = f"{settings.SERVICENOW_INSTANCE}/api/now/table/incident/{sys_id}"

        payload = {
            "work_notes": work_notes
        }

        update_response = requests.patch(
            update_url,
            auth=(settings.SERVICENOW_USER, settings.SERVICENOW_PASSWORD),
            json=payload
        )

        update_response.raise_for_status()

        logger.info(f"Work notes successfully updated for {incident_number}")

    except Exception:
        logger.exception("Failed to update ServiceNow work notes")