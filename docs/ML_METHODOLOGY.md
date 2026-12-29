# ML Methodology — Hyderabad Digital Twin

## Models (`Scikit-learn`)
- **Traffic Congestion:** `RandomForestRegressor` predicting `congestion_index` (0–100).
- **Flood Risk & Depth:** `RandomForestRegressor` (`waterlogging_depth_cm`) + `GradientBoostingClassifier` (`flood_probability`).
- **Air Pollution:** `RandomForestRegressor` predicting `pm25`, deriving `pm10`, `no2`, and composite `aqi`.
- **Energy Demand:** `RandomForestRegressor` predicting zone `demand_mw` and `load_factor`.

## Uncertainty & Explainability
- Tree-ensemble standard deviation provides per-prediction uncertainty bounds and confidence scores.
- `backend/app/ml/explainability.py` extracts normalized feature importance rankings exposed at `GET /api/v1/models/explain`.
- `backend/app/ml/evaluation.py` provides deterministic k-fold cross-validation (`MAE`, `R²` mean/std).

## Data Transparency
All training and baseline telemetry records generated in this repo carry `is_simulated=True` and `data_source="SIMULATED"`. Model outputs carry `data_source="PREDICTED"`.
