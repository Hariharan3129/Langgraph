from typing import TypedDict, List

class AgentState(TypedDict):
    question: str
    intent: str
    answer: str
    history: List