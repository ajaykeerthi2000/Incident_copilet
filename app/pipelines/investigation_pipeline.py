from app.agents.incident_graph import incident_graph


def run_investigation(incident):

    state = {
        "incident": incident,
        "retrieved_cases": [],
        "tool_outputs": [],
        "reasoning_trace": [],
        "confidence_score": 0.0,
        "iteration_count": 0,
        "analysis": {}
    }

    result = incident_graph.invoke(state)

    return result