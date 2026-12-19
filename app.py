import streamlit as st
from src.utils import load_css

st.set_page_config(page_title="Net Shield AI", page_icon="🛡️", layout="wide")
load_css()

st.title("🛡️ Net Shield AI")
st.subheader("Intelligent Network Intrusion Detection and Threat Monitoring System")
st.info("Use the pages in the sidebar to explore the dashboard, analyse a labelled dataset, and view live packet metadata.")
st.markdown("""
### Getting started
1. Put a labelled CSV file at `data/raw/dataset.csv`.
2. Run `python -m src.model_training` to train the baseline model.
3. Open **Threat Detection** to classify rows from the processed dataset.
4. Open **Network Monitor** for optional live packet metadata capture.

> This is an academic demonstration, not a replacement for a production network security system.
""")
