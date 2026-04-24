import os
from pathlib import Path
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage
from state import CouncilState


def load_prompt(name: str) -> str:
    return (Path(__file__).parent.parent / "prompts" / f"{name}.md").read_text()


def _get_llm() -> ChatGoogleGenerativeAI:
    return ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.3)


def _tavily_search(query: str) -> str:
    from tavily import TavilyClient
    client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
    results = client.search(query, max_results=5)
    snippets = [r.get("content", "") for r in results.get("results", [])]
    return "\n\n".join(snippets)


def market_analyst_agent(state: CouncilState) -> dict:
    print("[2/7] Market Analyst Agent running...")

    web_context = ""
    if os.getenv("TAVILY_API_KEY"):
        try:
            llm = _get_llm()
            query_msg = llm.invoke([HumanMessage(content=f"Extract a 5-8 word search query to find competitors and market trends for this product: {state.refined_idea}. Return only the query, nothing else.")])
            search_query = query_msg.content.strip()[:200]
            print(f"[Market Analyst Agent] Tavily search query: {search_query}")
            web_context = _tavily_search(search_query)
            web_context = f"\n\nWeb search results for additional context:\n{web_context}"
        except Exception as e:
            print(f"[Market Analyst Agent] Tavily search failed: {e}")
            web_context = ""

    human_content = f"Refined product idea: {state.refined_idea}{web_context}"
    messages = [
        SystemMessage(content=load_prompt("market_analyst")),
        HumanMessage(content=human_content),
    ]
    try:
        response = _get_llm().invoke(messages)
    except Exception as e:
        print(f"[Market Analyst Agent] Error: {e}")
        raise
    return {"market_analysis": response.content}
