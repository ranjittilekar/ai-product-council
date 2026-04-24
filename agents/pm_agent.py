from pathlib import Path
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage
from state import CouncilState


def load_prompt(name: str) -> str:
    return (Path(__file__).parent.parent / "prompts" / f"{name}.md").read_text()


def _get_llm() -> ChatGoogleGenerativeAI:
    return ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.3)


def pm_agent(state: CouncilState) -> dict:
    print("[4/7] PM Agent running...")
    human_content = (
        f"Refined product idea: {state.refined_idea}\n\n"
        f"Market analysis: {state.market_analysis}\n\n"
        f"User research: {state.user_research}"
    )
    messages = [
        SystemMessage(content=load_prompt("pm_agent")),
        HumanMessage(content=human_content),
    ]
    try:
        response = _get_llm().invoke(messages)
    except Exception as e:
        print(f"[PM Agent] Error: {e}")
        raise
    return {"prd_core": response.content}
