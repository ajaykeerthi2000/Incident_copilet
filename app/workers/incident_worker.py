import time

from app.connectors.servicenow_connector import ServiceNowConnector
from app.agents.incident_graph import run_graph
from app.services.servicenow_update_service import update_work_notes
from app.core.logger import logger
from langsmith import Client
import os

# Initialize LangSmith client
try:
    langsmith_client = Client()
    logger.info("LangSmith client initialized successfully")
except Exception as e:
    logger.error(f"LangSmith initialization failed: {e}")

from langsmith import trace

with trace("langsmith_connection_test"):
    logger.info("LangSmith test trace executed")

PROCESSED_INCIDENTS = set()

# 👇 TEST INCIDENT FILTER
TEST_INCIDENT = "INC0010003"


def normalize_incident(sn_incident):

    cmdb_ci_value = None

    cmdb_ci = sn_incident.get("cmdb_ci")

    if isinstance(cmdb_ci, dict):
        cmdb_ci_value = cmdb_ci.get("value")

    return {
        "number": sn_incident["number"],
        "short_description": sn_incident.get("short_description", ""),
        "description": sn_incident.get("description", ""),
        "cmdb_ci": cmdb_ci_value
    }


def build_state(incident):

    return {
        "incident": incident,
        "retrieved_cases": [],
        "tool_outputs": [],
        "reasoning_trace": [],
        "confidence_score": 0.0,
        "iteration_count": 0,
        "analysis": {}
    }


def format_work_notes(analysis):

    return f"""
AI Investigation Summary

Root Cause:
{analysis.get("root_cause")}

Summary:
{analysis.get("summary")}

Confidence Score:
{analysis.get("confidence_score")}
"""


def run_worker():

    connector = ServiceNowConnector()

    logger.info("Incident worker started")
    import os

    logger.info("LangSmith Debug Check")
    logger.info(f"LANGCHAIN_TRACING_V2 = {os.getenv('LANGCHAIN_TRACING_V2')}")
    logger.info(f"LANGCHAIN_PROJECT = {os.getenv('LANGCHAIN_PROJECT')}")
    logger.info(f"LANGCHAIN_API_KEY present = {bool(os.getenv('LANGCHAIN_API_KEY'))}")

    while True:

        try:

            incidents = connector.fetch_active_incidents()

            logger.info(f"Fetched {len(incidents)} active incidents")

            for sn_incident in incidents:

                number = sn_incident["number"]

                # 👇 Only process our test incident
                if number != TEST_INCIDENT:
                    continue

                if number in PROCESSED_INCIDENTS:
                    continue

                logger.info(f"Processing incident {number}")

                incident = normalize_incident(sn_incident)

                state = build_state(incident)

                # 👇 LangSmith traced graph execution
                result = run_graph(state)

                analysis = result.get("analysis")

                if isinstance(analysis, str):

                    analysis = {
                        "root_cause": "LLM detected issue",
                        "summary": analysis,
                        "confidence_score": result.get("confidence_score", 0.5)
                    }

                work_notes = format_work_notes(analysis)

                update_work_notes(number, work_notes)

                logger.info(f"Work notes updated for {number}")

                PROCESSED_INCIDENTS.add(number)

        except Exception:
            logger.exception("Incident worker failure")

        time.sleep(10)


if __name__ == "__main__":
    run_worker()