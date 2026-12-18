Add a new agent named $ARGUMENTS to the server.
1. Create `server/prompts/$ARGUMENTS.md` following the format of `rf.md` (JSON reply with finding, confidence, evidence, quoted_numbers).
2. Add "$ARGUMENTS" to `AGENTS` in `server/supervisor.py`.
3. If the agent needs new numbers, add them to `client/stats.py` (never let the agent compute them).
4. Add a test in `server/tests/` if validation changes.
5. Run `pytest -q` in `server/` and show me the result. Explain what you changed.
