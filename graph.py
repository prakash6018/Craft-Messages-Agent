# graph.py — Constructs the LangGraph workflow.
#
# Pipeline:
#   START → assemble_context → extract_insight → translate_for_audiences → format_output → END
#
# Each node reads from and writes to the shared AgentState.

from langgraph.graph import END, START, StateGraph

from nodes import assemble_context, extract_insight, format_output, translate_for_audiences
from state import AgentState


def build_graph():
    """Build and compile the four-node messaging agent graph."""

    workflow = StateGraph(AgentState)

    # Register nodes
    workflow.add_node("assemble_context", assemble_context)
    workflow.add_node("extract_insight", extract_insight)
    workflow.add_node("translate_for_audiences", translate_for_audiences)
    workflow.add_node("format_output", format_output)

    # Linear pipeline
    workflow.add_edge(START, "assemble_context")
    workflow.add_edge("assemble_context", "extract_insight")
    workflow.add_edge("extract_insight", "translate_for_audiences")
    workflow.add_edge("translate_for_audiences", "format_output")
    workflow.add_edge("format_output", END)

    return workflow.compile()
