from typing import TypedDict, List, Optional

class AgentState(TypedDict):
    problem: str
    refined_problem: Optional[str]
    reasoning_steps: List[str]
    final_answer: Optional[str]
    errors: List[str]
