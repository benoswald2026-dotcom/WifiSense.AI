"""receiver.py — runs on the ThinkPad. The ESP32 sends readings here.

YOUR JOB (build in this order, test after each)
  1. A FastAPI app with POST /reading that just prints what it receives.
     Test with curl before the ESP32 exists:
       curl -X POST localhost:5000/reading -H "Content-Type: application/json" -d "{\"device\":\"test\",\"networks\":[{\"ssid\":\"Home\",\"rssi\":-50,\"channel\":6}]}"
  2. Save each network reading into SQLite (table: readings with ts, device, ssid, rssi, channel).
  3. Every N readings: load the recent rows, call stats.compute(), and POST the
     result to the server's /analyze (address from a .env file, NOT hard-coded).
  4. Remember the latest "summary" from the server and return it in every reply,
     so the ESP32 can show it.
  5. If the server is offline, don't crash: reply "server offline".

HINTS
- sqlite3 is built into Python. Look up CREATE TABLE IF NOT EXISTS and executemany.
- `requests.post(url, json=..., timeout=...)` sends JSON. Wrap it in try/except.
- python-dotenv reads .env files (see .env.example).
- Run on 0.0.0.0 so other devices (the ESP32) can reach it.

QUESTION
- Step 3 waits for the AI, which can take 30+ seconds. The ESP32 is waiting for
  a reply the whole time. How could you avoid making it wait? (Look up background tasks.)
"""

# TODO
