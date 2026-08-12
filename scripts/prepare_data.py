
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parents[1]
src = BASE / "data" / "skill_gap.csv"
out = BASE / "feature_repo" / "data" / "skill_features.parquet"

df = pd.read_csv(src, parse_dates=["event_timestamp"])
df["curriculum_alignment"] = (df["curriculum_level"] + df["student_proficiency"]) / 20.0
df["market_pressure"] = (df["industry_demand"] - df["student_proficiency"]).clip(lower=0) / 10.0
df["hands_on_index"] = (df["projects_completed"] + df["certifications"]) / 11.0
df["placement_readiness"] = (
    0.40 * df["curriculum_alignment"] +
    0.35 * (1 - df["market_pressure"]) +
    0.25 * df["hands_on_index"]
)
df.to_parquet(out, index=False)
print(f"Prepared {len(df)} rows -> {out}")
