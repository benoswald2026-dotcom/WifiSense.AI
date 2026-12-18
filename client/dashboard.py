"""dashboard.py — Streamlit page: `streamlit run dashboard.py`

Streamlit turns a plain Python script into a web page.

YOUR JOB
  1. Title.
  2. Read the readings table from wifisense.db into a pandas DataFrame.
  3. Line chart: signal strength over time for the 5 strongest networks.
  4. Show the latest AI reports.
  5. A refresh button (or look up auto-refresh).

HINTS
- pd.read_sql("SELECT ...", sqlite3.connect("wifisense.db"))
- Timestamps -> pd.to_datetime(df["ts"], unit="s")
- st.line_chart wants one column per network: look up DataFrame.pivot_table.
"""

# TODO
