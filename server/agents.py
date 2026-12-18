"""agents.py — runs ONE agent: prompt + stats -> model -> check -> retry if needed.

Key idea: every agent is the SAME code. What makes them different is the
system prompt file in prompts/ (prompts/rf.md, prompts/anomaly.md, ...).

YOUR JOB
Write `run_agent(name: str, stats: dict) -> dict`:
  1. Load the system prompt from prompts/<name>.md
  2. Turn the stats dict into text (json.dumps with indent is readable).
  3. Ask the model (use ask_json from llm.py).
  4. Check the reply with check_reply from validation.py.
  5. If there are problems: add them to the message ("Your last reply had
     problems: ... Fix them.") and try again. At most 2 retries.
  6. Return the valid reply (add "agent": name so you know who said it).
     If it never becomes valid, return a reply with confidence 0 explaining that.

HINTS
- pathlib.Path(__file__).parent / "prompts" finds the prompts folder.
- A `for attempt in range(3):` loop with `return` on success is the whole retry logic.
- ask_json can raise ValueError (bad JSON). Treat that as a problem too, not a crash.

TEST IT (needs Ollama running)
    python -c "from agents import run_agent; print(run_agent('rf', {'networks':[{'ssid':'Home','mean_rssi':-52.0,'std_rssi':2.0,'min_rssi':-55.0,'max_rssi':-50.0}]}))"
"""


def run_agent(name: str, stats: dict) -> dict:
    raise NotImplementedError("Write me! See the notes at the top of this file.")
