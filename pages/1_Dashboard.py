import streamlit as st
import pandas as pd
from src.utils import DATA_PROCESSED
from src.alert_manager import read_alerts

st.set_page_config(page_title="Dashboard | Net Shield AI", layout="wide")
st.title("📊 Security Dashboard")
if DATA_PROCESSED.exists():
    df = pd.read_csv(DATA_PROCESSED)
    total = len(df)
    attacks = int((df["label"].str.lower() != "benign").sum()) if "benign" in set(df["label"].str.lower()) else 0
    a, b, c = st.columns(3)
    a.metric("Dataset records", f"{total:,}")
    b.metric("Non-benign records", f"{attacks:,}")
    c.metric("Label classes", df["label"].nunique())
    st.bar_chart(df["label"].value_counts())
else:
    st.warning("No processed dataset yet. Add data/raw/dataset.csv and run model training.")
alerts = read_alerts()
st.subheader("Saved monitoring alerts")
st.dataframe(alerts.tail(20), use_container_width=True)
