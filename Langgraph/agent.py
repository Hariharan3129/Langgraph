from langgraph.graph import StateGraph
from state import AgentState

from nodes.classifier_agent import classifier_agent
from nodes.casual_agent import casual_agent
from nodes.medical_agent import medical_agent
from nodes.refusal_agent import refusal_agent

workflow = StateGraph(AgentState)

workflow.add_node("classifier", classifier_agent)
workflow.add_node("casual", casual_agent)
workflow.add_node("medical", medical_agent)
workflow.add_node("refusal", refusal_agent)

workflow.set_entry_point("classifier")

workflow.add_conditional_edges(
    "classifier",
    lambda state: state["intent"],
    {
        "casual": "casual",
        "medical": "medical",
        "nonmedical": "refusal"
    }
)

workflow.add_edge("casual", "__end__")
workflow.add_edge("medical", "__end__")
workflow.add_edge("refusal", "__end__")

app = workflow.compile()