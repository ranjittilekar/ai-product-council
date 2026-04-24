import re
from pathlib import Path
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage
from state import CouncilState


def load_prompt(name: str) -> str:
    return (Path(__file__).parent.parent / "prompts" / f"{name}.md").read_text()


def _get_llm() -> ChatGoogleGenerativeAI:
    return ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.3)


def _parse_score(text: str) -> int | None:
    # Look for the score pattern in the Council Verdict section first
    verdict_match = re.search(r"Council Verdict.*?(\d{1,2})", text, re.DOTALL | re.IGNORECASE)
    if verdict_match:
        score = int(verdict_match.group(1))
        if 0 <= score <= 10:
            return score
    # Fallback: find any standalone 0-10 digit near "score"
    score_match = re.search(r"score[:\s]*([0-9]|10)\b", text, re.IGNORECASE)
    if score_match:
        return int(score_match.group(1))
    return None


def synthesis_agent(state: CouncilState) -> dict:
    print("[7/7] Synthesis Agent running...")
    human_content = (
        f"Raw idea: {state.raw_idea}\n\n"
        f"Refined idea: {state.refined_idea}\n\n"
        f"Market analysis: {state.market_analysis}\n\n"
        f"User research: {state.user_research}\n\n"
        f"PRD core: {state.prd_core}\n\n"
        f"Tech feasibility: {state.tech_feasibility}\n\n"
        f"Devil's advocate: {state.devils_advocate}"
    )
    messages = [
        SystemMessage(content=load_prompt("synthesis")),
        HumanMessage(content=human_content),
    ]
    try:
        response = _get_llm().invoke(messages)
    except Exception as e:
        print(f"[Synthesis Agent] Error: {e}")
        raise
    content = response.content
    return {
        "final_prd": content,
        "go_no_go_score": _parse_score(content),
    }
