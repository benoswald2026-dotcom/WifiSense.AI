# WifiSense.AI

Wi-Fi radar readings sent to an agent team for analysis: an ESP32-S3 sensor node and a self-hosted multi-agent AI that explains what the readings mean.

```
ESP32-S3 + OLED  --readings (JSON/HTTP :5000)-->  ThinkPad client  --stats (POST /analyze :8000)-->  Surface server (WSL)
       ^                                              |   SQLite + Streamlit                          |  agents -> Ollama :11434
       +------------------ one-line summary ----------+<------------------- checked AI report --------+
```

- Architecture: [docs/architecture.md](docs/architecture.md)
- Decisions log: [docs/decisions.md](docs/decisions.md)
- Working with Claude: [docs/claude-workflow.md](docs/claude-workflow.md)

**This repo is a blueprint.** Each file explains what it must do, with TODOs, hints and tests. I'm writing the implementation myself. Suggested order is in `CLAUDE.md` under Build order.

## Quick start
### Server (Surface, Ubuntu in WSL)
```bash
cd server
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```
### Client (ThinkPad)
```bash
cd client
python -m venv .venv && .venv\Scripts\activate     # Windows PowerShell
pip install -r requirements.txt
copy .env.example .env   # then set SERVER_URL
python receiver.py
```
### Firmware (ThinkPad, Arduino IDE)
1. Install ESP32 board support and the libraries **Adafruit SSD1306**, **Adafruit GFX**, **ArduinoJson**.
2. Copy `firmware/wifisense/config.example.h` to `config.h` and fill it in.
3. Board: ESP32S3 Dev Module. Upload.
