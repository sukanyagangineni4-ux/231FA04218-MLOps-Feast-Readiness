
from pathlib import Path
import pandas as pd
from feast import FeatureStore
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import accuracy_score, classification_report

BASE = Path(__file__).resolve().parents[1]
REPO = BASE / "feature_repo"
OUT = BASE / "results"
OUT.mkdir(exist_ok=True)

store = FeatureStore(repo_path=str(REPO))

raw = pd.read_parquet(REPO / "data" / "skill_features.parquet")
cols = [
    "curriculum_alignment", "market_pressure", "hands_on_index",
    "placement_readiness", "student_proficiency",
    "projects_completed", "certifications", "skill_gap_flag"
]

entity_df = raw[["skill_id", "event_timestamp", "skill_gap_flag"]].copy()
feature_refs = [f"career_skill_features:{c}" for c in cols]

historical = store.get_historical_features(
    entity_df=entity_df,
    features=feature_refs
).to_df()
historical.to_csv(OUT / "historical_features.csv", index=False)

model_df = historical.dropna().copy()
X = model_df[cols[:-1]]
y = model_df["skill_gap_flag"].astype(int)

split = max(1, int(len(model_df) * 0.70))
X_train, X_test = X.iloc[:split], X.iloc[split:]
y_train, y_test = y.iloc[:split], y.iloc[split:]

model = GradientBoostingClassifier(random_state=42)
model.fit(X_train, y_train)
pred = model.predict(X_test)
acc = accuracy_score(y_test, pred)

with open(OUT / "model_results.txt", "w") as f:
    f.write("MODEL RESULTS\n\n")
    f.write("Gradient Boosting Classifier\n")
    f.write(f"Accuracy: {acc:.4f}\n\n")
    f.write(classification_report(y_test, pred, zero_division=0))

# Materialize the latest feature values for online serving
store.materialize_incremental(end_date=pd.Timestamp.now(tz="UTC").to_pydatetime())

latest = raw.sort_values("event_timestamp").groupby("skill_id").tail(1)
query = latest[["skill_id"]].copy()
online = store.get_online_features(
    features=[f"career_skill_features:{c}" for c in cols[:-1]],
    entity_rows=query.to_dict("records"),
).to_dict()

import json
with open(OUT / "online_feature_output.json", "w") as f:
    json.dump(online, f, default=str, indent=2)

sample_id = int(latest.iloc[0]["skill_id"])
sample = latest[latest["skill_id"] == sample_id][cols[:-1]]
final_pred = int(model.predict(sample)[0])
label = "Development Gap Detected" if final_pred == 1 else "Ready / No Major Gap"

with open(OUT / "final_prediction.txt", "w") as f:
    f.write(f"Skill ID: {sample_id}\n")
    f.write(f"Prediction: {final_pred}\n")
    f.write(f"Result: {label}\n")

print(f"Accuracy: {acc:.4f}")
print(f"Final prediction: {label}")
