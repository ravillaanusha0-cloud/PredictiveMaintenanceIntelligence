# Implementation roadmap and acceptance criteria

## Phase 1 — Data engineering
- [x] Synthetic fleet and sensor readings
- [x] Basic sensor validation
- [x] CSV export
- [x] Unit tests for simulator, validation, and export
- [ ] Dataset ingestion with provenance and schema checks
- [ ] Exploratory analysis and data-quality report
- [ ] Feature engineering with tested transformations

## Phase 2 — Machine learning
- [ ] AI4I failure classification baseline
- [ ] Leakage review and time-aware/stratified evaluation as appropriate
- [ ] Logistic Regression and tree-based model comparison
- [ ] Precision, recall, F1, confusion matrix, ROC-AUC and PR-AUC
- [ ] Threshold selection based on explicit false-negative/false-positive costs
- [ ] Calibration and model artifact versioning
- [ ] Isolation Forest plus transparent statistical baselines
- [ ] Separate NASA C-MAPSS RUL regression pipeline

## Phase 3 — Explainability and decisions
- [ ] SHAP or permutation-based explanations
- [ ] Maintenance priority score with documented assumptions
- [ ] Maintenance event and outcome history
- [ ] Alert acknowledgement workflow

## Phase 4 — Product interface
- [ ] Multi-page Streamlit dashboard
- [ ] Machine explorer and sensor drill-down
- [ ] Simulator playback controls
- [ ] Prediction and anomaly views
- [ ] Downloadable reports

## Phase 5 — Production engineering
- [ ] FastAPI service with Pydantic schemas
- [ ] SQLAlchemy persistence
- [ ] MLflow experiment tracking and registry
- [ ] Drift and data-quality monitoring
- [ ] API/database/integration tests
- [ ] Docker and GitHub Actions

## Phase 6 — Portfolio readiness
- [ ] Architecture diagram and reproducible setup
- [ ] Screenshots and demo recording
- [ ] Experiment report with actual metrics
- [ ] Limitations and responsible-use statement
- [ ] Resume bullets based only on verified work
