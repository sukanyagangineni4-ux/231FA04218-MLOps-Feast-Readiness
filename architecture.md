# Architecture

Academic/Industry CSV
        |
        v
Feature Engineering
        |
        v
Parquet Offline Dataset
        |
        v
Feast FeatureView
        |
   +----+----+
   |         |
Historical  Online
Retrieval   Store
   |         |
   v         v
Model     Online Query
Training      |
   |          v
   +------> Prediction
