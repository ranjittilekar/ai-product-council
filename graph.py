from langgraph.graph import StateGraph, START, END

from state import CouncilState
from agents.scoping import scoping_agent
from agents.market_analyst import market_analyst_agent
from agents.user_research import user_research_agent
from agents.pm_agent import pm_agent
from agents.tech_feasibility import tech_feasibility_agent
from agents.devils_advocate import devils_advocate_agent
from agents.synthesis import synthesis_agent

_builder = StateGraph(CouncilState)

_builder.add_node("scoping", scoping_agent)
_builder.add_node("market_analyst", market_analyst_agent)
_builder.add_node("user_research", user_research_agent)
_builder.add_node("pm_agent", pm_agent)
_builder.add_node("tech_feasibility", tech_feasibility_agent)
_builder.add_node("devils_advocate", devils_advocate_agent)
_builder.add_node("synthesis", synthesis_agent)

_builder.add_edge(START, "scoping")
_builder.add_edge("scoping", "market_analyst")
_builder.add_edge("market_analyst", "user_research")
_builder.add_edge("user_research", "pm_agent")
_builder.add_edge("pm_agent", "tech_feasibility")
_builder.add_edge("tech_feasibility", "devils_advocate")
_builder.add_edge("devils_advocate", "synthesis")
_builder.add_edge("synthesis", END)

council_graph = _builder.compile()
