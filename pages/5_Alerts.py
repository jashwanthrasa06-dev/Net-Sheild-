import streamlit as st
from src.alert_manager import read_alerts

st.set_page_config(page_title="Alerts | Net Shield AI", layout="wide")
st.title("🚨 Security Alerts")
alerts = read_alerts()
if alerts.empty:
    st.info("No alerts have been recorded yet.")
else:
    st.metric("Recorded alerts", len(alerts))
    st.dataframe(alerts.sort_index(ascending=False), use_container_width=True)
    st.download_button("Download alerts CSV", alerts.to_csv(index=False), "security_alerts.csv", "text/csv")
