from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

df = pd.read_csv(BASE_DIR / "datasets" / "network_telemetry.csv")

dashboard = (
    df.groupby("site_id")
    .agg({
        "risk_score":"mean",
        "latency_ms":"mean",
        "bandwidth_usage_percent":"mean",
        "cpu_usage_percent":"mean",
        "failure_type":"count"
    })
    .reset_index()
)

dashboard.columns = [

    "Site",

    "Average Risk",

    "Average Latency",

    "Average Bandwidth",

    "Average CPU",

    "Total Records"

]

print(dashboard)

dashboard.to_csv(
    BASE_DIR / "analysis" / "dashboard_data.csv",
    index=False
)

print("dashboard_data.csv created successfully!")