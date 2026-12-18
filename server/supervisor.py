"""Runs the agents, then asks the model to merge their checked reports."""
import json

from agents import run_agent
from llm import ask_json

AGENTS = ["rf", "anomaly"]  # add "channel", "optimize" later


def analyze(stats: dict) -> dict:
    reports = [run_agent(name, stats) for name in AGENTS]

    system = open(__file__.replace("supervisor.py", "prompts/supervisor.md")).read()
    merged = ask_json(system, json.dumps({"stats": stats, "reports": reports}, indent=2))

    return {
        "summary": str(merged.get("summary", ""))[:40],  # short enough for the OLED
        "details": merged.get("details", ""),
        "disagreements": merged.get("disagreements", []),
        "reports": reports,
    }
