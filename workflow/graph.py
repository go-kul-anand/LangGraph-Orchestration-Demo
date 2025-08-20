from langgraph.graph import StateGraph, END
from .state import State
from agents.researcher import research_node
from agents.summarizer import summarize_node

def build_graph():
    graph = StateGraph(State)

    # Add nodes
    graph.add_node("researcher", research_node)
    graph.add_node("summarizer", summarize_node)

    # Define flow
    graph.set_entry_point("researcher")
    graph.add_edge("researcher", "summarizer")
    graph.add_edge("summarizer", END)

    return graph.compile()
