def route_based_on_confidence(state):

    confidence = state["confidence_score"]
    iteration = state["iteration_count"]

    if confidence >= 0.8:
        return "end"

    if iteration >= 3:
        return "end"

    return "tool_loop"