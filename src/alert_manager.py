from pathlib import Path
import pandas as pd
from src.utils import ROOT

LOG_PATH = ROOT / "logs" / "security_logs.csv"

def save_alerts(alert_df):
    if alert_df is None or alert_df.empty:
        return
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    header = not LOG_PATH.exists()
    alert_df.to_csv(LOG_PATH, mode="a", header=header, index=False)

def read_alerts():
    if LOG_PATH.exists():
        return pd.read_csv(LOG_PATH)
    return pd.DataFrame()
