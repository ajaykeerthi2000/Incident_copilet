from app.tools.retrieval_tool import retrieve_similar_incidents
from app.tools.log_tool import analyze_logs
from app.tools.metrics_tool import get_metrics
from app.services.ci_service import resolve_ci
from app.ai.groq_client import run_llm


def test_pipeline():

    print("\n========= INCIDENT INPUT =========")

    incident = {
        "short_description": "Users unable to send emails",
        "description": "Multiple employees report email sending failure",
        "cmdb_ci": "109562a3c611227500a7b7ff98cc0dc7"
    }

    print(incident)

    # -----------------------------------
    # Step 1: Retrieve similar incidents
    # -----------------------------------

    print("\n========= RAG RETRIEVAL =========")

    incident_text = incident["short_description"] + " " + incident["description"]

    similar_cases = retrieve_similar_incidents(incident_text)

    for case in similar_cases:
        print(case)

    # -----------------------------------
    # Step 2: Resolve CI
    # -----------------------------------

    print("\n========= CI RESOLUTION =========")

    ci_name = resolve_ci(incident["cmdb_ci"])

    print("CI NAME:", ci_name)

    # -----------------------------------
    # Step 3: Logs Tool
    # -----------------------------------

    print("\n========= LOG ANALYSIS =========")

    logs = analyze_logs(ci_name)

    for log in logs:
        print(log)

    # -----------------------------------
    # Step 4: Metrics Tool
    # -----------------------------------

    print("\n========= METRICS ANALYSIS =========")

    metrics = get_metrics(ci_name)

    print(metrics)

    # -----------------------------------
    # Step 5: AI Reasoning
    # -----------------------------------

    print("\n========= AI REASONING =========")

    prompt = f"""
You are an SRE incident analyst.

Incident:
{incident}

Similar Cases:
{similar_cases}

Logs:
{logs}

Metrics:
{metrics}

Determine:
1. probable root cause
2. investigation summary
3. confidence score between 0 and 1
"""

    response = run_llm(prompt)

    print(response)


if __name__ == "__main__":
    test_pipeline()