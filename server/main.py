"""main.py — the server's front door, using FastAPI.

A web framework turns Python functions into web addresses. When another
computer sends a request to http://<surface-ip>:8000/analyze, FastAPI calls
your function and sends back what it returns (as JSON).

YOUR JOB
  1. Create a FastAPI app.
  2. GET  /health   -> returns {"ok": true}   (build this first; it proves the server works)
  3. POST /analyze  -> takes the stats JSON, calls analyze() from supervisor.py, returns the result.

HINTS
- FastAPI tutorial "First Steps" covers steps 1-2 in about 10 lines.
- For the request body, look up Pydantic models (`class Stats(BaseModel): ...`).
  What fields does the client send? See docs/architecture.md, "Data flow".
- Run:  uvicorn main:app --host 0.0.0.0 --port 8000 --reload
- Then open http://localhost:8000/docs  (FastAPI makes a test page for free).
"""

# TODO
