import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from validation import check_reply  # noqa: E402

STATS = {"networks": [{"ssid": "Home", "mean_rssi": -52.3, "std_rssi": 2.1}]}


def test_valid_reply():
    reply = {"finding": "Strong signal", "confidence": 0.9, "evidence": ["-52.3 dBm"],
             "quoted_numbers": [-52.3]}
    assert check_reply(reply, STATS) == []


def test_missing_field():
    assert check_reply({"finding": "x"}, STATS)


def test_bad_confidence():
    reply = {"finding": "x", "confidence": 1.5, "evidence": []}
    assert any("confidence" in p for p in check_reply(reply, STATS))


def test_made_up_number_rejected():
    reply = {"finding": "x", "confidence": 0.5, "evidence": [], "quoted_numbers": [-70]}
    assert any("not in the stats" in p for p in check_reply(reply, STATS))
