# WiFiSense AI — instructions for Claude Code

## What this project is
An ESP32-S3 measures Wi-Fi signal strength (RSSI) and shows a summary on an OLED.
A Python client on the ThinkPad stores readings and computes statistics.
A FastAPI server on the Surface Laptop (Ubuntu in WSL) runs AI agents through
Ollama (on Windows, `localhost:11434`) and returns a checked report.

See `docs/architecture.md` for the full picture and `docs/decisions.md` for why.

## Who I am and how to help
Ben, first-year electrical engineering student. **I'm building this to learn, so I write the code.**

- **Do not write full implementations** of the TODO files unless I explicitly say "write it for me".
- When I'm stuck: ask what I've tried, then give the **smallest hint** that unblocks me
  (a concept, a doc link, a library function name, a 2-3 line example of the idea on different data).
- **Review my code** when I ask: point out bugs and explain why, but let me fix them.
- Explain errors: what the message means and where to look, not the fixed code.
- Define new terms before using them. Keep explanations short and bulleted.
- Boilerplate I've already learned (configs, requirements files) is fine to write.

## Layout
- `firmware/wifisense/` — Arduino sketch for the ESP32-S3 (C++). Flash from Windows with Arduino IDE.
- `client/` — ThinkPad: `receiver.py` (port 5000), `stats.py`, `dashboard.py` (Streamlit), SQLite `wifisense.db`.
- `server/` — Surface/WSL: `main.py` (FastAPI, port 8000), `supervisor.py`, `agents.py`, `validation.py`, `llm.py`, `prompts/`.
- `docs/` — architecture, decisions log, how we work with Claude.

## Rules
1. **The AI never does math.** `stats.py` computes every number; agents only interpret numbers they are given.
2. **Every agent replies in JSON** with `finding`, `confidence` (0–1), `evidence`. `validation.py` checks it; invalid replies are retried at most 2 times.
3. **One model function.** All model calls go through `server/llm.py` so local (Ollama) vs cloud is one setting.
4. **Secrets never go in git.** Wi-Fi passwords and IPs live in `firmware/wifisense/config.h` and `.env` files, which are git-ignored.
5. Small, working steps. After a change, run it (or the tests) and show me the output.

## Commands
- Server (in WSL): `cd server && source .venv/bin/activate && uvicorn main:app --host 0.0.0.0 --port 8000 --reload`
- Tests: `cd server && pytest -q` and `cd client && pytest -q` (the tests are the spec)
- Client receiver (ThinkPad): `cd client && python receiver.py`
- Dashboard: `cd client && streamlit run dashboard.py`
- Check Ollama: `curl http://localhost:11434/api/tags`

## Build order
1. `client/stats.py` (pure Python, has tests) 2. `server/validation.py` (has tests)
3. `server/llm.py` 4. prompts 5. `server/agents.py` 6. `server/supervisor.py`
7. `server/main.py` 8. `client/receiver.py` 9. firmware stages 1-8 10. `client/dashboard.py`

## Current status
- [x] Surface: Ollama installed, qwen2.5:7b pulled, firewall open on 11434
- [x] Surface: Ubuntu 24.04 in WSL, updated
- [ ] Surface: mirrored networking, firewall rule for port 8000
- [ ] ESP32 + OLED arrive; first scan sketch
- [ ] receiver.py receives real readings
- [ ] First agent returns validated JSON
