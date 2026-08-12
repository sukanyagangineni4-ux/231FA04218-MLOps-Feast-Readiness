# Academic-Industry Readiness Feature Store Using Feast

## Student Details
- Name: Sukanya
- Register Number: 231FA04218
- Section: Section-9

## Problem Statement
Build a Feast-based feature store for academic-industry readiness data and use the same feature definitions for historical model training and online prediction.

## Dataset
- 12 skill entities
- 120 time-stamped observations
- Synthetic academic/industry observations
- Target: `skill_gap_flag`

## Engineered Features
- `curriculum_alignment`
- `market_pressure`
- `hands_on_index`
- `placement_readiness`

Retained model features include proficiency, projects, and certifications.

## Architecture
Raw CSV -> Feature Engineering -> Parquet Offline Data -> Feast FeatureView -> Historical Retrieval -> Gradient Boosting Model -> Online Materialization -> Online Retrieval -> Prediction

## Main Components
- Entity: `career_skill`
- FeatureView: `career_skill_features`
- Feast project: `sukanya_readiness_project`
- Model: Gradient Boosting Classifier

## Run
```bash
pip install -r requirements.txt
python scripts/prepare_data.py
cd feature_repo
feast apply
cd ..
python scripts/run_project.py
```

## Generated Results
- `results/historical_features.csv`
- `results/model_results.txt`
- `results/online_feature_output.json`
- `results/final_prediction.txt`
