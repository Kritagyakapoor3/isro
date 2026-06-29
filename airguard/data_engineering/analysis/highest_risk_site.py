from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

df = pd.read_csv(BASE_DIR/"datasets"/"network_telemetry.csv")

risk = (
    df.groupby("site_id")["risk_score"]
      .mean()
      .sort_values(ascending=False)
      .reset_index()
)

risk.columns = ["Site", "Average Risk Score"]

print(risk)

risk.to_csv(
    BASE_DIR/"analysis"/"highest_risk_site.csv",
    index=False
)