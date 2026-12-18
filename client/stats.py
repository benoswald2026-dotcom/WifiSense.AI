"""All the math lives here. The AI only ever sees these numbers."""
import numpy as np


def compute(rows: list[dict], window_seconds: int) -> dict:
    """rows: [{"ssid", "rssi", "channel"}] collected over the window."""
    by_ssid: dict[str, list[dict]] = {}
    for r in rows:
        by_ssid.setdefault(r["ssid"] or "(hidden)", []).append(r)

    channel_counts: dict[int, int] = {}
    networks = []
    for ssid, items in by_ssid.items():
        rssi = np.array([i["rssi"] for i in items], dtype=float)
        channel = items[-1]["channel"]
        channel_counts[channel] = channel_counts.get(channel, 0) + 1
        networks.append({
            "ssid": ssid,
            "channel": channel,
            "samples": int(rssi.size),
            "mean_rssi": round(float(rssi.mean()), 1),
            "std_rssi": round(float(rssi.std()), 1),
            "min_rssi": round(float(rssi.min()), 1),
            "max_rssi": round(float(rssi.max()), 1),
        })

    for n in networks:
        n["networks_on_channel"] = channel_counts[n["channel"]]

    networks.sort(key=lambda n: n["mean_rssi"], reverse=True)
    return {"window_seconds": window_seconds, "networks": networks[:10]}
