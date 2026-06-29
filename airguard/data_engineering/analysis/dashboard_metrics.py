import pandas as pd

df = pd.read_csv("data_engineering/datasets/network_telemetry.csv")

metrics = {

    "Total Devices":
    df["device_id"].nunique(),

    "Healthy Records":
    (df["failure_type"]=="NORMAL").sum(),

    "Predicted Failures":
    (df["failure_type"]!="NORMAL").sum(),

    "Average Latency":
    round(df["latency_ms"].mean(),2),

    "Average CPU":
    round(df["cpu_usage_percent"].mean(),2),

    "Average Risk":
    round(df["risk_score"].mean(),2),

    "Maximum Risk":
    df["risk_score"].max()
}

print(metrics)

pd.DataFrame(
    metrics.items(),
    columns=["Metric","Value"]
).to_csv(
    "dashboard_metrics.csv",
    index=False
)