import streamlit as st
import pandas as pd
from src.network_capture import capture_packets
from src.threat_detection import rule_based_flags
from src.alert_manager import save_alerts

st.set_page_config(page_title="Network Monitor | Net Shield AI", layout="wide")
st.title("🌐 Network Packet Monitor")
st.warning("Capture only traffic on a network/device you own or have explicit permission to monitor. On Windows, install Npcap and run the terminal as Administrator.")
count = st.slider("Maximum packets", 5, 200, 30)
timeout = st.slider("Capture timeout (seconds)", 3, 30, 10)
if st.button("Start packet capture", type="primary"):
    try:
        with st.spinner("Capturing packets..."):
            rows = capture_packets(count=count, timeout=timeout)
        df = pd.DataFrame(rows)
        if df.empty:
            st.info("No IPv4 packets were captured during this window.")
        else:
            flagged = rule_based_flags(df)
            st.dataframe(flagged, use_container_width=True)
            alerts = flagged[flagged["rule_alert"] != "No simple rule matched"]
            if not alerts.empty:
                save_alerts(alerts)
                st.error(f"{len(alerts)} packet(s) matched a simple review rule.")
    except Exception as exc:
        st.error(f"Capture failed: {exc}")
        st.caption("Check Npcap installation, administrator permissions, and interface availability.")
