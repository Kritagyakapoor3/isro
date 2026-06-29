from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

df = pd.read_csv(BASE_DIR/"datasets"/"network_telemetry.csv")

dashboard = {

    "total_devices": int(df["device_id"].nunique()),

    "healthy_records": int((df["failure_type"]=="NORMAL").sum()),

    "predicted_failures": int((df["failure_type"]!="NORMAL").sum()),

    "average_latency": round(df["latency_ms"].mean(),2),

    "average_cpu": round(df["cpu_usage_percent"].mean(),2),

    "average_risk": round(df["risk_score"].mean(),2)

}

import json

with open(BASE_DIR/"integration"/"dashboard_data.json","w") as f:
    json.dump(dashboard,f,indent=4)

print("dashboard_data.json created")