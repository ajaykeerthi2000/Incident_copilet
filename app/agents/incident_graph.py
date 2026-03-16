from typing import TypedDict, List, Dict
from langgraph.graph import StateGraph, END
from langsmith import traceable

from app.agents.nodes import (
    retrieve_cases_node,
    reasoning_node,
    tool_loop_node,
)

from app.agents.routing import route_based_on_confidence


class IncidentState(TypedDict):
    incident: Dict
    retrieved_cases: List[Dict]
    tool_outputs: List[Dict]
    reasoning_trace: List[str]
    confidence_score: float
    iteration_count: int
    analysis: Dict


def build_graph():

    workflow = StateGraph(IncidentState)

    # Nodes
    workflow.add_node("retrieve_cases", retrieve_cases_node)
    workflow.add_node("reasoning", reasoning_node)
    workflow.add_node("tool_loop", tool_loop_node)

    # Entry
    workflow.set_entry_point("retrieve_cases")

    # Flow
    workflow.add_edge("retrieve_cases", "reasoning")

    workflow.add_conditional_edges(
        "reasoning",
        route_based_on_confidence,
        {
            "tool_loop": "tool_loop",
            "end": END,
        },
    )

    workflow.add_edge("tool_loop", "reasoning")

    return workflow.compile()


incident_graph = build_graph()


@traceable(name="incident_investigation_graph")
def run_graph(state):

    print("DEBUG: Graph execution started")
    print("DEBUG: Incident:", state.get("incident"))

    result = incident_graph.invoke(state)

    print("DEBUG: Graph execution completed")
    print("DEBUG: Result:", result)

    return result