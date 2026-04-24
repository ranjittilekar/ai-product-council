from pathlib import Path
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage
from state import CouncilState


def load_prompt(name: str) -> str:
    return (Path(__file__).parent.parent / "prompts" / f"{name}.md").read_text()


def _get_llm() -> ChatGoogleGenerativeAI:
    return ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.3)


def scoping_agent(state: CouncilState) -> dict:
    print("[1/7] Scoping Agent running...")
    messages = [
        SystemMessage(content=load_prompt("scoping")),
        HumanMessage(content=f"Product idea: {state.raw_idea}"),
    ]
    try:
        response = _get_llm().invoke(messages)
    except Exception as e:
        print(f"[Scoping Agent] Error: {e}")
        raise
    return {"refined_idea": response.content}
