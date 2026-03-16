def build_reasoning_prompt(incident, similar_cases):

    context = "\n".join([
        f"{case['number']} : {case['short_description']}"
        for case in similar_cases
    ])

    prompt = f"""
You are an incident investigation assistant.

Current Incident:
{incident}

Similar Historical Incidents:
{context}

Analyze the incident and suggest:

1. probable root cause
2. investigation steps
3. confidence score (0-1)
"""

    return prompt