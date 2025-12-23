from langgraph.graph import StateGraph, END
from app.state import AgentState
from app.nodes import validate_input, reasoning_step, finalize_output

def create_graph():
    workflow = StateGraph(AgentState)

    # nodes
    workflow.add_node("input", validate_input)
    workflow.add_node("reasoning", reasoning_step)
    workflow.add_node("output", finalize_output)

    # edges
    workflow.set_entry_point("input")
    
    workflow.add_edge("input", "reasoning")
    workflow.add_edge("reasoning", "output")
    workflow.add_edge("output", END)

    # Compile
    app = workflow.compile()
    return app
