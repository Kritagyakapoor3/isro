from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

df = pd.read_csv(BASE_DIR / "datasets" / "network_telemetry.csv")

failure_stats = (
    df["failure_type"]
    .value_counts()
    .reset_index()
)

failure_stats.columns = ["Failure Type", "Count"]

print(failure_stats)

failure_stats.to_csv(
    BASE_DIR / "analysis" / "failure_statistics.csv",
    index=False
)

print("failure_statistics.csv created successfully!")