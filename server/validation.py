"""validation.py — plain-code checks on what an agent says. NO AI in this file.

Why? Small models make mistakes and sometimes invent numbers. Code can catch
that reliably; another AI can't.

YOUR JOB
Write `check_reply(reply: dict, stats: dict) -> list[str]`.
It returns a list of problems (strings). An EMPTY list means the reply is valid.

Check, in order:
  1. The reply has the fields "finding", "confidence", "evidence".
     (If any are missing, return right away. The other checks need them.)
  2. "confidence" is a number from 0 to 1.
  3. "finding" is a non-empty string.
  4. Grounding: every number in reply["quoted_numbers"] (if present) actually
     appears in the stats (mean_rssi, min_rssi, max_rssi or std_rssi of some network).
     Compare after rounding to 1 decimal place.

HINTS
- Sets are handy: `required - reply.keys()` gives the missing fields.
- `isinstance(x, (int, float))` checks for a number.
- Build a set of all known numbers from stats first, then check each quoted number.

CHECK YOUR WORK
    pytest -q            (run inside server/; tests are in tests/test_validation.py)
All 4 tests should pass. Read the tests: they are the specification.
"""


def check_reply(reply: dict, stats: dict) -> list[str]:
    raise NotImplementedError("Write me! See the notes at the top of this file.")
