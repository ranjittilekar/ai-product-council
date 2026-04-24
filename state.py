from typing import Optional
from pydantic import BaseModel


class CouncilState(BaseModel):
    """Shared state passed between all nodes in the AI Product Council LangGraph graph."""

    raw_idea: str
    refined_idea: Optional[str] = None
    market_analysis: Optional[str] = None
    user_research: Optional[str] = None
    prd_core: Optional[str] = None
    tech_feasibility: Optional[str] = None
    devils_advocate: Optional[str] = None
    final_prd: Optional[str] = None
    go_no_go_score: Optional[int] = None
