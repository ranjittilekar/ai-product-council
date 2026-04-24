from pathlib import Path
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage
from state import CouncilState


def load_prompt(name: str) -> str:
    return (Path(__file__).parent.parent / "prompts" / f"{name}.md").read_text()


def _get_llm() -> ChatGoogleGenerativeAI:
    return ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.3)


def devils_advocate_agent(state: CouncilState) -> dict:
    print("[6/7] Devil's Advocate Agent running...")
    human_content = (
        f"Refined product idea: {state.refined_idea}\n\n"
        f"PRD core: {state.prd_core}\n\n"
        f"Tech feasibility: {state.tech_feasibility}"
    )
    messages = [
        SystemMessage(content=load_prompt("devils_advocate")),
        HumanMessage(content=human_content),
    ]
    try:
        response = _get_llm().invoke(messages)
    except Exception as e:
        print(f"[Devil's Advocate Agent] Error: {e}")
        raise
    return {"devils_advocate": response.content}
