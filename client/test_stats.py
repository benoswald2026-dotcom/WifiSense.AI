"""Spec for stats.py. Make these pass."""
from stats import compute

ROWS = [
    {"ssid": "Home", "rssi": -50, "channel": 6},
    {"ssid": "Home", "rssi": -54, "channel": 6},
    {"ssid": "Neighbor", "rssi": -80, "channel": 6},
    {"ssid": "Cafe", "rssi": -70, "channel": 11},
]


def test_groups_and_sorts():
    out = compute(ROWS, 30)
    assert [n["ssid"] for n in out["networks"]] == ["Home", "Cafe", "Neighbor"]


def test_math():
    home = compute(ROWS, 30)["networks"][0]
    assert home["samples"] == 2
    assert home["mean_rssi"] == -52.0
    assert home["std_rssi"] == 2.0
    assert home["min_rssi"] == -54.0 and home["max_rssi"] == -50.0


def test_channel_congestion():
    nets = {n["ssid"]: n for n in compute(ROWS, 30)["networks"]}
    assert nets["Home"]["networks_on_channel"] == 2
    assert nets["Cafe"]["networks_on_channel"] == 1
