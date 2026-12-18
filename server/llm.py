"""llm.py — the ONE place that talks to the AI model.

Why one place? So switching from Ollama (local) to a cloud model later means
editing only this file.

YOUR JOB
Write a function `ask_json(system_prompt: str, user_content: str) -> dict` that:
  1. Sends two messages to the model: a "system" message (the agent's job)
     and a "user" message (the data).
  2. Asks Ollama to force a JSON reply.
  3. Turns the reply text into a Python dict and returns it.
  4. Raises ValueError if the reply isn't valid JSON.

HINTS
- Library: `ollama` (pip install ollama). Look up `ollama.Client(host=...)` and `.chat(...)`.
- Ollama runs on Windows; from WSL (mirrored mode) it's at http://localhost:11434
- `.chat()` takes `model`, `messages` (a list of {"role": ..., "content": ...}),
  and a `format` option. What value makes the reply JSON?
- The reply text is somewhere inside the returned object. Print it once to find it.
- `json.loads(text)` turns JSON text into a dict.
- Read the model name from an environment variable so you can swap it later.

TEST IT
    python -c "from llm import ask_json; print(ask_json('Reply in JSON with key hello', 'hi'))"
"""

# TODO: imports


def ask_json(system_prompt: str, user_content: str) -> dict:
    raise NotImplementedError("Write me! See the notes at the top of this file.")
