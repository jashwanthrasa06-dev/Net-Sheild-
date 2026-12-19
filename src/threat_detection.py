import pandas as pd

def rule_based_flags(packet_df):
    """Simple educational indicators over packet summaries; not a full IDS."""
    if packet_df.empty:
        return packet_df.assign(rule_alert=pd.Series(dtype=str))
    result = packet_df.copy()
    alerts = []
    for _, row in result.iterrows():
        reasons = []
        if row.get("destination_port") in {23, 445, 3389}:
            reasons.append("Review sensitive destination port")
        if row.get("protocol") not in {"TCP", "UDP", "1", "6", "17"}:
            reasons.append("Uncommon IP protocol")
        alerts.append("; ".join(reasons) if reasons else "No simple rule matched")
    result["rule_alert"] = alerts
    return result
