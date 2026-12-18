"""stats.py — ALL the math lives here. The AI only ever sees these numbers.

INPUT  rows: a list of readings like {"ssid": "Home", "rssi": -52, "channel": 6}
       collected over a time window (many readings per network).
OUTPUT {"window_seconds": ..., "networks": [ {...one dict per network...} ]}

For each network (group the rows by ssid), compute:
  samples              how many readings
  mean_rssi            average signal (dBm)
  std_rssi             standard deviation: how much the signal jumps around
  min_rssi, max_rssi   weakest and strongest reading
  channel              its Wi-Fi channel
  networks_on_channel  how many networks share that channel (congestion!)
Round to 1 decimal. Sort strongest first. Keep the top 10.

HINTS
- A dict of lists is the classic way to group: by_ssid.setdefault(ssid, []).append(row)
- numpy: np.mean, np.std, np.min, np.max on a list of numbers.
- Hidden networks have an empty ssid. What will you call them?

CHECK YOUR WORK
    pytest -q   (tests in client/test_stats.py)
"""


def compute(rows: list[dict], window_seconds: int) -> dict:
    raise NotImplementedError("Write me! See the notes at the top of this file.")
