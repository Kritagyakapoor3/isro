from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

df = pd.read_csv(BASE_DIR / "datasets" / "network_telemetry.csv")

alerts = df[df["failure_type"] != "NORMAL"]

alerts = alerts[
    [
        "site_id",
        "risk_score",
        "failure_type",
        "failure_in_minutes"
    ]
].head(10)

alerts.columns = [

    "site",

    "risk",

    "prediction",

    "time_to_failure"

]

alerts["severity"] = alerts["risk"].apply(

    lambda x: "HIGH"
    if x >= 80
    else "MEDIUM"
)

alerts.to_json(

    BASE_DIR / "integration" / "demo_alerts.json",

    orient="records",

    indent=4

)

print("demo_alerts.json created successfully!")