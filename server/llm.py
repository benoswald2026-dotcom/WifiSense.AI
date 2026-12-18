"""One place for every model call, so local vs cloud is a single setting."""
import json
import os

import ollama

MODEL = os.getenv("WIFISENSE_MODEL", "qwen2.5:7b")
OLLAMA_HOST = os.getenv("OLLAMA_HOST_URL", "http://localhost:11434")

_client = ollama.Client(host=OLLAMA_HOST)


def ask_json(system_prompt: str, user_content: str) -> dict:
    """Send a prompt to the model and return its reply parsed as JSON.

    Raises ValueError if the reply is not valid JSON.
    """
    response = _client.chat(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_content},
        ],
        format="json",  # Ollama forces the reply to be JSON
        options={"temperature": 0.2},
    )
    text = response["message"]["content"]
    try:
        return json.loads(text)
    except json.JSONDecodeError as err:
        raise ValueError(f"Model did not return JSON: {text[:200]}") from err
