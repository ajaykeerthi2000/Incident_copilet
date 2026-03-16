import requests

from app.core.config import settings
from app.core.logger import logger


class ServiceNowConnector:

    def __init__(self):
        self.base_url = settings.SERVICENOW_INSTANCE
        self.auth = (settings.SERVICENOW_USER, settings.SERVICENOW_PASSWORD)

    def fetch_active_incidents(self, limit: int = 100):
        """
        Fetch ACTIVE incidents from ServiceNow
        Used by the Investigation Pipeline (LangGraph)

        Active states:
        1 = New
        2 = In Progress
        3 = On Hold
        """

        url = f"{self.base_url}/api/now/table/incident"

        params = {
            "sysparm_limit": limit,
            "sysparm_query": "stateIN1,2,3",
            "sysparm_fields": (
                "number,"
                "short_description,"
                "description,"
                "category,"
                "priority,"
                "cmdb_ci,"
                "state,"
                "opened_at,"
                "sys_updated_on"
            )
        }

        try:

            response = requests.get(
                url,
                auth=self.auth,
                params=params
            )

            response.raise_for_status()

            data = response.json()["result"]

            logger.info(f"Fetched {len(data)} ACTIVE incidents")

            return data

        except Exception:
            logger.exception("Failed to fetch active incidents")
            raise

    def fetch_closed_incidents(self, limit: int = 200):
        """
        Fetch CLOSED / RESOLVED incidents from ServiceNow
        Used by the Embedding Pipeline

        Closed states:
        6 = Resolved
        7 = Closed
        """

        url = f"{self.base_url}/api/now/table/incident"

        params = {
            "sysparm_limit": limit,
            "sysparm_query": "stateIN6,7",
            "sysparm_fields": (
                "number,"
                "short_description,"
                "description,"
                "category,"
                "priority,"
                "cmdb_ci,"
                "state,"
                "opened_at,"
                "resolved_at,"
                "sys_updated_on"
            )
        }

        try:

            response = requests.get(
                url,
                auth=self.auth,
                params=params
            )

            response.raise_for_status()

            data = response.json()["result"]

            logger.info(f"Fetched {len(data)} CLOSED incidents")

            return data

        except Exception:
            logger.exception("Failed to fetch closed incidents")
            raise