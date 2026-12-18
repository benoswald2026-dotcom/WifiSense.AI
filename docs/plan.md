# WiFiSense AI plan (revised)

Dec 15, 2026 · @ben

## Scope changes

The plan keeps its goal, an ESP32 that senses Wi-Fi and gets an AI report back, but uses fewer new tools so it fits a part-time winter break.

| Original | Revised | Why |
| --- | --- | --- |
| ESP-IDF (pure C) | Arduino on the ESP32 | Wi-Fi scan and OLED take a few lines each |
| MQTT broker | Plain HTTP with JSON | One less tool to learn |
| React + TypeScript dashboard | Streamlit (Python) | Live graphs in an afternoon |
| LangGraph | Plain Python functions | Agents are just Ollama calls with different prompts |
| Four agents at once | Two agents + supervisor first | Add the rest if time allows |
| Clustering and classification | Standard-deviation check or Isolation Forest | Simple and measurable |
| Second laptop on Windows | Ubuntu Server on the second laptop | Learn Linux; lean always-on server |
| Model size open | Qwen 2.5 7B (drop to a 3B model if slow) | Fits in 16 GB RAM |

## System architecture

Three devices, three jobs: the ESP32 senses, the ThinkPad stores and shows, and the server thinks.

*Diagram: Readings flow down to the server; reports flow back up (WiFiSense AI · 3 devices, the files on each, and the ports between them)*

- All three connect to your home router, so traffic never leaves the house. Each device has a local IP address; a port is the numbered door a program listens on.
- **You control the server** from a ThinkPad terminal with `ssh ben@192.168.1.50`. The project files stay on the server; you edit and run them remotely, with or without Claude Code.
- **Programs talk to programs** with HTTP requests to an IP plus a port. Nobody types the questions: receiver.py forwards stats automatically and gets the report back.
- Ollama is an app installed on the server, not a file in the project. Your Python files only send it requests on port 11434.
- To reuse this for another project, keep main.py, supervisor.py and validation.py, and swap the prompts and checks.

## Week-by-week plan

Each week ends with something that works on its own, so a slow week never breaks the next one.

### Week 1: ESP32 and screen

- [ ] Order parts: ESP32-S3-DevKitC-1U, 0.96" SSD1306 I2C OLED, two breadboards, data USB-C cable, LEDs + 220 Ω resistors
- [ ] Install Arduino IDE (or VS Code + PlatformIO) with ESP32 board support
- [ ] Upload a hello-world sketch and read it in the serial monitor
- [ ] Blink an LED on a GPIO pin
- [ ] Wire the OLED: VCC to 3V3, GND to GND, SDA to GPIO 8, SCL to GPIO 9
- [ ] Run a Wi-Fi scan and show the top networks + RSSI on the OLED

Done when: the board shows nearby networks and signal strength on its own screen.

### Week 2: Data to the ThinkPad

- [ ] Write receiver.py: a small FastAPI app that accepts JSON readings from the ESP32
- [ ] Have the ESP32 POST its scan results every few seconds
- [ ] Save readings to SQLite
- [ ] Write stats.py: average RSSI, variation, and an anomaly flag with NumPy
- [ ] Build dashboard.py in Streamlit: RSSI over time per network

Done when: readings from the ESP32 show up live in a graph on the ThinkPad.

### Week 3: Server and agents

- [ ] Set up the server and pass the connection test (see Server setup and connection test)
- [ ] Write the RF agent and the anomaly agent as Python functions
- [ ] Force JSON replies with fixed fields: finding, confidence, evidence
- [ ] Add validation in code: check fields, check quoted numbers against the real stats
- [ ] Write the supervisor: call both agents, combine, flag disagreements
- [ ] Expose it as POST /analyze on the server

Done when: one batch of real readings produces a combined AI report.

### Week 4: Close the loop and demo

- [ ] ThinkPad sends stats to the server and shows the report on the dashboard
- [ ] Return a one-line summary to the ESP32 and show it on the OLED
- [ ] Add the critic loop (max 3 attempts) if time allows
- [ ] Add the network-optimization agent if time allows
- [ ] Write the README and record a demo video

Done when: the full loop runs from sensor to screen and back.

## Server setup and connection test

**Update:** the server laptop is a Surface Laptop 7 (Snapdragon), so Ubuntu can’t be installed on its drive. The steps below are replaced by [Surface server setup: Windows + Ubuntu (WSL)](https://claude.ai/artifact/8VCFsiAvGTDM5ESfMmKsZ7): Ollama runs on Windows and the project code runs in Ubuntu through WSL.

The second laptop becomes an always-on Ubuntu server, and nothing in Week 3 starts until the ThinkPad can get an answer from it.

1. Back up anything on the second laptop. Installing Ubuntu Server erases Windows.
2. Do the whole install on the second laptop (the Surface Laptop), following \[Ubuntu Server setup on the Surface Laptop\](https://claude.ai/artifact/FgfBg1Qzara4pfBo47HZYa): download the Ubuntu Server 24.04 LTS ISO, write it to a USB stick (8 GB or more) with Rufus, restart, press the boot menu key (often F12) and pick the USB. Choose "use entire disk" and tick "Install OpenSSH server". Then run sudo apt update and sudo apt upgrade.
3. Set the laptop to stay awake with the lid closed and while plugged in.
4. In the router settings, reserve a fixed local IP for it (example: 192.168.1.50).
5. From the ThinkPad terminal, log in with `ssh ben@192.168.1.50`. From here on, the server is run from the ThinkPad.
6. Install Ollama and pull the model: `ollama pull qwen2.5:7b`. Test it with `ollama run qwen2.5:7b`.
7. Let Ollama listen to the home network: set `OLLAMA_HOST=0.0.0.0` and restart it. Allow port 11434 on the firewall for the home network only.
8. **Connection test from the ThinkPad:** `curl http://192.168.1.50:11434/api/tags`. A list of models back means the network link works.
9. Install Python packages on the server: `pip install ollama fastapi uvicorn`.
10. Start a one-line FastAPI test app on port 8000 and call it from the ThinkPad with curl. A reply means your own server code is reachable too.

**Chat page (Open WebUI):** install Open WebUI on the server with Docker and point it at Ollama. Open `http://192.168.1.50:3000` in a browser on the ThinkPad for a ChatGPT-style page running on your own model. It is separate from the agent system and useful for testing prompts before they go into an agent.

**DISA-STIG hardening (after everything works):** attach a free Ubuntu Pro token, install the Ubuntu Security Guide, and run `sudo usg audit disa_stig` for a report. Apply rules with `sudo usg fix disa_stig` only through a tailored profile that keeps SSH and Ollama working. This is why the server runs 24.04 LTS: it has an official DISA STIG, and 26.04 does not yet. Full steps are in Part 6 of the setup doc.

If step 8 or 10 fails, check in order: same Wi-Fi network, correct IP, server awake, firewall rule, OLLAMA\_HOST set.

## Models: local now, cloud later

The server runs the agent code; which model does the thinking is a setting in one small function.

| Job | Model | Why |
| --- | --- | --- |
| Wi-Fi summaries (this project) | Local: Qwen 2.5 7B on Ollama | Free, private, always on; agents only fill in numbers Python already worked out |
| Hard reasoning jobs later | Cloud: Anthropic API | Much smarter; pay-as-you-go, billed separately from Pro |
| Writing the code | Claude Code (Pro) | Builds the system; not one of the agents |

- Run Claude Code on the ThinkPad for ThinkPad projects, or on the server over SSH for projects that live there. Inside tmux, long jobs keep running after the ThinkPad closes.
- If 7B is too slow, switch to a 3B model, roughly twice as fast.

## Cut for now

These wait until the core loop works: CSI sensing, promiscuous mode, MQTT, React dashboard, LangGraph, cloud model via the Anthropic API, agent self-evaluation, TLS encryption, and remote access with Tailscale.
