"""Plain-code checks on agent replies. No AI here."""

REQUIRED_FIELDS = {"finding", "confidence", "evidence"}


def check_reply(reply: dict, stats: dict) -> list[str]:
    """Return a list of problems with an agent reply. Empty list = valid."""
    problems = []

    missing = REQUIRED_FIELDS - reply.keys()
    if missing:
        problems.append(f"missing fields: {sorted(missing)}")
        return problems

    conf = reply["confidence"]
    if not isinstance(conf, (int, float)) or not 0 <= conf <= 1:
        problems.append("confidence must be a number from 0 to 1")

    if not isinstance(reply["finding"], str) or not reply["finding"].strip():
        problems.append("finding must be a non-empty string")

    # Grounding: any RSSI value the agent quotes must exist in the stats.
    known = _known_numbers(stats)
    for number in reply.get("quoted_numbers", []):
        if round(float(number), 1) not in known:
            problems.append(f"quoted number {number} is not in the stats")

    return problems


def _known_numbers(stats: dict) -> set[float]:
    numbers = set()
    for net in stats.get("networks", []):
        for key in ("mean_rssi", "min_rssi", "max_rssi", "std_rssi"):
            if key in net:
                numbers.add(round(float(net[key]), 1))
    return numbers
