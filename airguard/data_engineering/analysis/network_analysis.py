from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

df = pd.read_csv(BASE_DIR / "datasets" / "network_telemetry.csv")

site_health = (
    df.groupby("site_id")["risk_score"]
      .mean()
      .reset_index()
)

site_health.columns = [
    "site",
    "risk_score"
]

site_health.to_json(
    BASE_DIR / "integration" / "network_health.json",
    orient="records",
    indent=4
)

print("network_health.json created successfully!")