import re
import sys
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

from graph import council_graph  # noqa: E402 — must come after load_dotenv
from state import CouncilState  # noqa: E402


def slugify(text: str) -> str:
    slug = text.lower().replace(" ", "_")
    slug = re.sub(r"[^\w]", "", slug)
    return slug[:40]


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python main.py \"<product idea>\"")
        sys.exit(1)

    raw_idea = sys.argv[1]
    print("AI Product Council | Analyzing your idea...")

    initial_state = CouncilState(raw_idea=raw_idea)
    result = council_graph.invoke(initial_state)

    final_prd = result.get("final_prd") if isinstance(result, dict) else getattr(result, "final_prd", None)
    if final_prd is None:
        print("Error: synthesis agent returned no output.")
        sys.exit(1)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"PRD_{slugify(raw_idea)}_{timestamp}.md"
    output_path = Path(__file__).parent / "output" / filename

    output_path.write_text(final_prd, encoding="utf-8")
    print(f"Done. PRD saved to output/{filename}")


if __name__ == "__main__":
    main()
