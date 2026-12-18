"""supervisor.py — runs every agent, then merges their reports into one answer.

YOUR JOB
Write `analyze(stats: dict) -> dict`:
  1. Run each agent in a list (start with ["rf", "anomaly"]) using run_agent.
  2. Send the stats AND all the agent reports to the model with the
     prompts/supervisor.md system prompt.
  3. Return a dict with:
       "summary"        short text (<= 40 characters) for the OLED
       "details"        a few sentences for the dashboard
       "disagreements"  list of conflicts between agents
       "reports"        the raw agent reports

QUESTIONS TO THINK ABOUT
- Should the supervisor's reply also be validated? What could you check?
- What should happen if every agent failed?
- The OLED is 128x64 pixels. How do you guarantee the summary fits?
"""


def analyze(stats: dict) -> dict:
    raise NotImplementedError("Write me! See the notes at the top of this file.")
