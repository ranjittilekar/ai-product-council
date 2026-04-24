# AI Product Council

A multi-agent LangGraph pipeline that stress-tests product ideas the way a real council would — by running them through seven specialized roles before anyone writes a line of code. Built by a Senior PM who got tired of PRDs that looked rigorous but had never been challenged. The council runs scoping, market analysis, user research, core requirements, technical feasibility, and a devil's advocate review, then hands everything to a CPO agent to synthesize into a final PRD with a go/no-go score. The whole thing runs in one command.

---

## Architecture

```
  Your idea
     │
     ▼
┌─────────────┐
│   Scoping   │  Removes ambiguity. Defines what it is, who it's for, what's out of scope.
└──────┬──────┘
       │
       ▼
┌──────────────────┐
│  Market Analyst  │  Competitors, market segment, tailwinds and headwinds.
└────────┬─────────┘
         │
         ▼
┌───────────────┐
│ User Research │  2–3 personas, 3 user stories, 2 Jobs-to-be-Done.
└──────┬────────┘
       │
       ▼
┌──────────┐
│ PM Agent │  Problem statement, goals, non-goals, success metrics, MVP scope.
└────┬─────┘
     │
     ▼
┌───────────────────┐
│ Tech Feasibility  │  Complexity rating, integrations, build vs buy, key unknowns.
└────────┬──────────┘
         │
         ▼
┌──────────────────┐
│ Devil's Advocate │  Risk register. Challenges every major assumption. No softening.
└────────┬─────────┘
         │
         ▼
┌───────────┐
│ Synthesis │  CPO-level final PRD. Names contradictions. Issues a go/no-go score 0–10.
└─────┬─────┘
      │
      ▼
  output/PRD_*.md
```

---

## Setup

```bash
git clone https://github.com/ranjittilekar/ai-product-council.git
cd ai-product-council
pip install -r requirements.txt
cp .env.example .env
# Fill in your API keys in .env
```

---

## API Keys

**Gemini API key** (required) — used for all 7 agents via `gemini-2.5-flash`.
Get a free key at [aistudio.google.com](https://aistudio.google.com). Add it to `.env` as `GOOGLE_API_KEY`.

**Tavily API key** (optional) — used by the Market Analyst agent for live web search.
Get a free key at [tavily.com](https://tavily.com). Add it to `.env` as `TAVILY_API_KEY`.
If not set, the market analyst falls back to LLM-only reasoning and flags it in its output.

Your `.env` should look like:

```
GOOGLE_API_KEY=your_gemini_key_here
TAVILY_API_KEY=your_tavily_key_here  # optional
```

---

## Usage

```bash
python main.py "your product idea here"
```

The pipeline prints a status line as each agent runs, then saves the final PRD to `output/`.

---

## Example Ideas to Try

```bash
python main.py "A Slack bot that automatically writes your weekly status update from your Jira tickets"

python main.py "An app that helps independent landlords screen tenants without a property management company"

python main.py "A browser extension that summarizes SaaS pricing pages into a plain-English comparison"
```

---

## Sample Output Structure

The final PRD written to `output/PRD_*.md` follows this section order, as synthesized by the CPO agent:

```
## 1. Refined Problem Statement
## 2. Market Landscape
## 3. User Research
## 4. Product Requirements
## 5. Technical Feasibility
## 6. Risk Register
## 7. Council Verdict
```

The Council Verdict includes a **go/no-go score (0–10)**, a rationale, and recommended next steps before any build begins.

---

## Why This Architecture

**Why LangGraph?**
LangGraph gives you explicit state — every agent reads from and writes to a typed `CouncilState` object. That means the output of each agent is inspectable, the pipeline is debuggable, and adding or swapping an agent later doesn't require rewiring anything implicit. It's the difference between a pipeline you can reason about and one you have to run to understand.

**Why sequential instead of parallel?**
Each agent in this council deliberately depends on the one before it. The PM agent needs the market analysis and user research to write meaningful requirements — not just the raw idea. Running agents in parallel would mean each one is reasoning from the same thin input, which defeats the purpose. The sequential chain is the product: context compounds at each step, just like it does in a real review.

**Why prompts in separate files?**
Prompts are the product spec for each agent. They should be readable, diffable, and editable without touching Python. Keeping them in `prompts/*.md` means a PM can iterate on the scoping agent's output without opening a code file, and a developer can swap the LLM without touching the prompt. Separation of concerns — it applies to AI pipelines too.

---

## Tech Stack

| Component | Tool |
|---|---|
| Orchestration | [LangGraph](https://github.com/langchain-ai/langgraph) |
| LLM | Gemini 2.5 Flash via `langchain-google-genai` |
| Web search | Tavily (optional) |
| State schema | Pydantic v2 |
| Config | python-dotenv |
| Output | Markdown files |

---

## License

MIT