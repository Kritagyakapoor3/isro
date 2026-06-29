from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

df = pd.read_csv(BASE_DIR / "datasets" / "network_telemetry.csv")

device_health = (
    df.groupby("device_id")
    .agg({
        "risk_score":"mean",
        "cpu_usage_percent":"mean",
        "memory_usage_percent":"mean",
        "latency_ms":"mean"
    })
    .reset_index()
)

device_health.columns = [
    "Device",
    "Average Risk",
    "Average CPU",
    "Average Memory",
    "Average Latency"
]

print(device_health)

device_health.to_csv(
    BASE_DIR / "analysis" / "device_health.csv",
    index=False
)

print("device_health.csv created successfully!")