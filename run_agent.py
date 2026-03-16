from app.agents.incident_graph import incident_graph


incident = {
    "short_description": "Users unable to send emails",
    "description": "Multiple employees report email sending failure",
    "cmdb_ci": "109562a3c611227500a7b7ff98cc0dc7",
}


state = {
    "incident": incident,
    "retrieved_cases": [],
    "tool_outputs": [],
    "reasoning_trace": [],
    "confidence_score": 0.0,
    "iteration_count": 0,
}

result = incident_graph.invoke(state)

print("\nFINAL STATE\n")
print(result)