import os, requests, pandas as pd
import streamlit as st
from dotenv import load_dotenv

load_dotenv()
BACKEND = os.getenv("BACKEND_URL", "http://localhost:8000")

st.set_page_config(page_title="SafeSight AI", layout="wide")
st.title("🦺 SafeSight AI — Workplace Safety Monitor")

with st.sidebar:
    st.header("Settings")
    st.text_input("Backend URL", value=BACKEND, key="backend_url")
    st.caption("Set BACKEND_URL env var in Docker/host if needed.")

col1, col2 = st.columns([1, 2], gap="large")

with col1:
    st.subheader("System Health")
    try:
        r = requests.get(f"{st.session_state.backend_url}/health", timeout=2)
        st.success("Backend OK" if r.ok else "Backend Issue")
    except Exception as e:
        st.error(f"Backend unreachable: {e}")

    st.subheader("About")
    st.write("""
    • Detects PPE violations (no_helmet, no_vest, no_gloves) in real time  
    • Logs incidents with snapshot, summary, and action suggestion  
    • Sends Email/Slack alerts (if configured)
    """)

with col2:
    st.subheader("Recent Incidents")
    limit = st.slider("How many to show", 5, 100, 20)
    def load_incidents():
        try:
            resp = requests.get(f"{st.session_state.backend_url}/incidents/?limit={limit}", timeout=5)
            if resp.ok:
                return pd.DataFrame(resp.json())
            return pd.DataFrame([])
        except Exception:
            return pd.DataFrame([])

    df = load_incidents()
    if df.empty:
        st.info("No incidents recorded yet.")
    else:
        # Reorder/format
        show_cols = [c for c in ["id","label","confidence","source","image_path","summary","action","created_at"] if c in df.columns]
        st.dataframe(df[show_cols], use_container_width=True)
        # Optionally preview last snapshot (file path on backend container/host)
        last_row = df.iloc[0]
        st.caption("Latest incident summary:")
        st.code(last_row.get("summary", ""), language="text")
