"""Streamlit dashboard: streamlit run dashboard.py"""
import sqlite3

import pandas as pd
import streamlit as st

st.set_page_config(page_title="WiFiSense AI", layout="wide")
st.title("WiFiSense AI")

con = sqlite3.connect("wifisense.db")
try:
    readings = pd.read_sql("SELECT * FROM readings ORDER BY ts DESC LIMIT 5000", con)
    reports = pd.read_sql("SELECT * FROM reports ORDER BY ts DESC LIMIT 5", con)
except Exception:
    st.info("No data yet. Start receiver.py and power the ESP32.")
    st.stop()

readings["time"] = pd.to_datetime(readings["ts"], unit="s")
top = readings.groupby("ssid")["rssi"].mean().sort_values(ascending=False).head(5).index

st.subheader("Signal strength over time (dBm)")
chart = readings[readings["ssid"].isin(top)].pivot_table(index="time", columns="ssid", values="rssi")
st.line_chart(chart)

st.subheader("Latest AI reports")
for _, r in reports.iterrows():
    st.markdown(f"**{r['summary']}** — {r['details']}")

st.button("Refresh")
