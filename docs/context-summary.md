# WiFiSense AI — context summary (as of 2026-12-18)

Everything important from the planning chat that isn't already in the other files.

## Hardware
- ThinkPad P14s (x64, 32 GB RAM): main laptop. Writes code, runs `client/`, flashes the ESP32 with Arduino IDE.
- Surface Laptop 7th Edition (Snapdragon / ARM, 16 GB RAM, Windows 11 Pro): the server.
- Ordering: ESP32-S3-DevKitC-1 (built-in PCB antenna, chosen over -1U), 0.96" SSD1306 I2C OLED, 2 breadboards, LEDs + 220 Ω resistors, jumper wires.
- Wiring: OLED VCC→3V3, GND→GND, SDA→GPIO 8, SCL→GPIO 9. Status LED via 220 Ω resistor. No voltage divider needed (board regulator makes 3.3 V from USB).
- Apple USB-C to USB-C cable works for flashing (carries data). Bought a Memorex USB 3.1 flash drive; not needed now.

## What happened with the server (and why WSL)
- Tried to install Ubuntu Server from USB on the Surface. Failed because the Surface has a Snapdragon (ARM) chip and the ISO was x64.
- Changing Secure Boot triggered BitLocker recovery; fixed by setting Secure Boot back to "Microsoft only".
- Native Ubuntu on Snapdragon Surface is experimental (Wi-Fi/boot problems); dual boot has the same issue.
- Decision: keep Windows, run Ollama on Windows, run project code in Ubuntu 24.04 via WSL.
- STIG hardening dropped for now (needs standalone Ubuntu Server; option later via Hyper-V VM).

## Setup progress on the Surface
- Done: never sleep when plugged in, lid closed = do nothing, home Wi-Fi = Private, Ollama installed, qwen2.5:7b pulled, OLLAMA_HOST=0.0.0.0, Windows firewall rule for port 11434 (Private), WSL + Ubuntu 24.04 installed (username `benos`), apt update/upgrade.
- Not done: mirrored networking (`.wslconfig` attempt got stuck in PowerShell; use the WSL Settings app → Networking → Mirrored), Hyper-V firewall rule for port 8000, curl check from Ubuntu, Python venv in `~/wifisense`, test from ThinkPad, fixed IP reservation in the router (deferred until before flashing the ESP32 with the Surface's address).

## Project files
- Repo created on the ThinkPad at `Documents\wifisense` (code, docs, CLAUDE.md). Slash commands need moving from `claude-commands/` into `.claude/commands/`.
- Next: push to a private GitHub repo, clone into `~/wifisense` on the Surface (in Ubuntu).

## Choices and reasoning worth remembering
- Local model for this project (free, private); agents only fill in numbers Python computed. Cloud API (pay-as-you-go, separate from Pro) only for harder jobs later, via `llm.py`.
- Claude Code builds the system; it is not one of the agents. It can run on the ThinkPad or on the server over SSH (tmux keeps long jobs running).
- Keep code inside Ubuntu (`~/wifisense`), not OneDrive. OneDrive `WiFiSense` folder is for notes/screenshots.
- Reaching the server from outside home (e.g., from VT): use Tailscale, never port-forward Ollama (it has no password).
- Flash the ESP32 from Windows (WSL doesn't see USB devices by default).
- WSL stops when no Ubuntu window/program is running; keep the window open while the server runs.

## Ben's learning preferences
First-year EE student. Explain from the basics, define terms before using them, bullet points, keep code simple.
