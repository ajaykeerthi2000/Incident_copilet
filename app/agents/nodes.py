import re

from app.tools.retrieval_tool import retrieve_similar_incidents
from app.tools.log_tool import analyze_logs
from app.tools.metrics_tool import get_metrics
from app.services.ci_service import resolve_ci
from app.ai.groq_client import run_llm
import json

# -----------------------------
# Retrieve Similar Incidents
# -----------------------------
def retrieve_cases_node(state):

    incident = state["incident"]

    incident_text = (
        incident.get("short_description", "") +
        " " +
        incident.get("description", "")
    )

    cases = retrieve_similar_incidents(incident_text)

    state["retrieved_cases"] = cases

    return state


# -----------------------------
# Reasoning Node (LLM)
# -----------------------------


import json
import re
from app.ai.groq_client import run_llm


def _extract_json(text: str):
    """
    Extract first JSON object from a string.
    Handles cases where the model wraps JSON in text or ```json fences.
    """
    # Try fenced code block first
    fence = re.search(r"```json\s*(\{.*?\})\s*```", text, re.DOTALL | re.IGNORECASE)
    if fence:
        return fence.group(1)

    # Try any JSON object
    obj = re.search(r"\{.*\}", text, re.DOTALL)
    if obj:
        return obj.group(0)

    return None


def reasoning_node(state):

    incident = state["incident"]
    cases = state.get("retrieved_cases", [])
    tools = state.get("tool_outputs", [])

    prompt = f"""
You are an SRE incident investigation AI.

Analyze the incident and RETURN ONLY VALID JSON.

Incident:
{incident}

Similar Incidents:
{cases}

Observability Evidence:
{tools}

Return JSON EXACTLY in this format:

{{
  "root_cause": "short root cause",
  "summary": "short investigation summary",
  "confidence_score": 0.0
}}

Rules:
- confidence_score must be between 0 and 1
- DO NOT include explanations
- DO NOT include markdown
- RETURN JSON ONLY
"""

    response = run_llm(prompt)

    # store raw reasoning
    state["reasoning_trace"].append(response)

    confidence = 0.5
    analysis = {
        "root_cause": "unknown",
        "summary": "LLM output parsing failed",
        "confidence_score": 0.5
    }

    try:
        json_str = _extract_json(response)

        if json_str:
            result = json.loads(json_str)

            confidence = float(result.get("confidence_score", 0.5))

            if confidence > 1:
                confidence = confidence / 100

            analysis = result

    except Exception:
        pass

    state["confidence_score"] = confidence
    state["analysis"] = analysis

    return state

# -----------------------------
# Tool Execution Node
# -----------------------------
def tool_loop_node(state):

    incident = state["incident"]

    ci_sys_id = incident.get("cmdb_ci")

    ci_name = resolve_ci(ci_sys_id)

    logs = []
    metrics = {}

    if ci_name:
        logs = analyze_logs(ci_name)
        metrics = get_metrics(ci_name)

    state["tool_outputs"] = [
        {"logs": logs},
        {"metrics": metrics},
    ]

    state["iteration_count"] += 1

    return state