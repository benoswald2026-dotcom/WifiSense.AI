# Architecture

Three devices, three jobs: the **ESP32 senses**, the **ThinkPad stores and shows**, the **Surface thinks**.

```mermaid
flowchart LR
  subgraph ESP["ESP32-S3 (breadboard)"]
    FW[wifisense.ino<br/>Wi-Fi scan, RSSI] --> OLED[OLED screen]
  end
  subgraph TP["ThinkPad (client)"]
    RX[receiver.py :5000] --> DB[(wifisense.db)]
    RX --> ST[stats.py]
    DB --> DASH[dashboard.py<br/>Streamlit]
  end
  subgraph SF["Surface Laptop 7 (server)"]
    subgraph WSL["Ubuntu in WSL"]
      API[main.py FastAPI :8000] --> SUP[supervisor.py]
      SUP --> AG[agents.py]
      SUP --> VAL[validation.py]
      AG --> LLM[llm.py]
    end
    OLL[Ollama on Windows :11434<br/>qwen2.5:7b]
  end
  FW -- "readings JSON (HTTP POST)" --> RX
  RX -- "one-line summary (HTTP reply)" --> FW
  ST -- "stats (POST /analyze)" --> API
  API -- "checked report (JSON)" --> RX
  LLM -- "prompt + numbers" --> OLL
```

## Data flow
1. ESP32 scans every few seconds and POSTs `{"device": "esp32-1", "networks": [{"ssid","rssi","channel"}]}` to `receiver.py`.
2. `receiver.py` saves rows to SQLite, and every N readings asks `stats.py` for numbers (mean, std, min/max, drops, channel congestion).
3. The stats go to the server's `POST /analyze`.
4. `supervisor.py` runs each agent, `validation.py` checks every reply against the real stats, bad replies are retried (max 2), then the supervisor merges them and flags disagreements.
5. The report comes back; the receiver keeps its one-line `summary` and returns it to the ESP32 in the next reply, which shows it on the OLED.

## Ports
| Port | Where | What |
|---|---|---|
| 5000 | ThinkPad | `receiver.py` (ESP32 → ThinkPad) |
| 8000 | Surface (WSL, mirrored) | FastAPI `/analyze` |
| 11434 | Surface (Windows) | Ollama |

## Reusing this for other projects
Keep `main.py`, `supervisor.py`, `validation.py`, `llm.py`. Swap the files in `prompts/` and the checks in `validation.py`.
