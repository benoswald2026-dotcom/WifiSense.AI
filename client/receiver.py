"""Runs on the ThinkPad. The ESP32 posts readings here; the reply carries the latest summary."""
import os
import sqlite3
import time

import requests
import uvicorn
from dotenv import load_dotenv
from fastapi import FastAPI

import stats

load_dotenv()
SERVER_URL = os.getenv("SERVER_URL", "http://192.168.1.50:8000")
ANALYZE_EVERY = int(os.getenv("ANALYZE_EVERY", "10"))
DB = "wifisense.db"

app = FastAPI(title="WiFiSense receiver")
state = {"count": 0, "summary": "waiting for AI...", "window_start": time.time()}


def db():
    con = sqlite3.connect(DB)
    con.execute("""CREATE TABLE IF NOT EXISTS readings
                   (ts REAL, device TEXT, ssid TEXT, rssi INTEGER, channel INTEGER)""")
    con.execute("""CREATE TABLE IF NOT EXISTS reports (ts REAL, summary TEXT, details TEXT)""")
    return con


@app.post("/reading")
def reading(payload: dict):
    now = time.time()
    with db() as con:
        con.executemany(
            "INSERT INTO readings VALUES (?, ?, ?, ?, ?)",
            [(now, payload.get("device", "esp32"), n["ssid"], n["rssi"], n["channel"])
             for n in payload.get("networks", [])],
        )
    state["count"] += 1
    if state["count"] % ANALYZE_EVERY == 0:
        analyze_window(payload.get("device", "esp32"))
    return {"summary": state["summary"]}


def analyze_window(device: str):
    start = state["window_start"]
    with db() as con:
        rows = [dict(zip(("ssid", "rssi", "channel"), r)) for r in
                con.execute("SELECT ssid, rssi, channel FROM readings WHERE ts >= ?", (start,))]
    if not rows:
        return
    payload = {"device": device, **stats.compute(rows, int(time.time() - start))}
    try:
        report = requests.post(f"{SERVER_URL}/analyze", json=payload, timeout=120).json()
        state["summary"] = report.get("summary", "no summary")
        with db() as con:
            con.execute("INSERT INTO reports VALUES (?, ?, ?)",
                        (time.time(), report.get("summary"), report.get("details")))
    except requests.RequestException as err:
        state["summary"] = "server offline"
        print("Server error:", err)
    state["window_start"] = time.time()


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=5000)
