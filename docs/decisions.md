# Decisions log

Short records of choices and why, newest first. (Companies call these ADRs: architecture decision records.)

| Date | Decision | Why | Alternatives considered |
|---|---|---|---|
| 2026-12-16 | Server = Windows + Ubuntu in WSL on the Surface Laptop 7 | Snapdragon (ARM) chip can't run the x64 Ubuntu installer; native ARM Ubuntu is experimental | Dual boot (same problem), Ubuntu Server in Hyper-V (later, if STIG wanted) |
| 2026-12-16 | Ollama runs on Windows, code runs in WSL | Ollama has a native Windows ARM build; WSL reaches it at localhost with mirrored networking | Ollama inside WSL |
| 2026-12-15 | Local model qwen2.5:7b for all agents | Free, private; agents only interpret numbers | Cloud API for hard jobs later via `llm.py` |
| 2026-12-15 | HTTP + JSON instead of MQTT | One less tool to learn | MQTT with Mosquitto |
| 2026-12-15 | Streamlit dashboard instead of React | Live graphs in pure Python | React + TypeScript |
| 2026-12-15 | Plain Python agents instead of LangGraph | Agents are just model calls with different prompts | LangGraph |
| 2026-12-15 | Python does all math; AI only interprets | Small models hallucinate numbers | Letting agents compute |
