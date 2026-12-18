"""Each agent = one system prompt + the shared model call + validation and retry."""
import json
from pathlib import Path

from llm import ask_json
from validation import check_reply

PROMPTS = Path(__file__).parent / "prompts"
MAX_RETRIES = 2


def _load(name: str) -> str:
    return (PROMPTS / f"{name}.md").read_text()


def run_agent(name: str, stats: dict) -> dict:
    """Run one agent on the stats, retrying with feedback if its reply is invalid."""
    system = _load(name)
    content = "Stats:\n" + json.dumps(stats, indent=2)

    for attempt in range(MAX_RETRIES + 1):
        try:
            reply = ask_json(system, content)
            problems = check_reply(reply, stats)
        except ValueError as err:
            reply, problems = {}, [str(err)]

        if not problems:
            reply["agent"] = name
            reply["attempts"] = attempt + 1
            return reply

        content += "\n\nYour last reply had problems: " + "; ".join(problems) + ". Fix them."

    return {"agent": name, "finding": "no valid reply", "confidence": 0.0,
            "evidence": problems, "attempts": MAX_RETRIES + 1}
