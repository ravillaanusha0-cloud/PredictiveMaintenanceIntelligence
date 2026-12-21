# Predictive Maintenance Intelligence System

An end-to-end portfolio project for industrial machine-health monitoring and predictive maintenance. This repository currently contains a working synthetic sensor simulator, data validation, CSV export, command-line demo, and automated tests. The ML, API, dashboard, database, explainability, and monitoring modules are planned for subsequent implementation; they are not represented as finished features.

## What works in this version

- Creates a reproducible fleet of configurable virtual machines.
- Generates timestamped temperature, vibration, pressure, rotational-speed, workload, and machine-age readings.
- Validates identifiers, timestamps, numeric values, and configurable sanity bounds.
- Exports generated readings to CSV using Python's standard library.
- Runs automated unit tests without importing NumPy or pandas.

All generated readings are synthetic. They are for software development and demonstration, not real industrial safety decisions. The degradation equations and validation bounds are illustrative assumptions, not calibrated physical models or certified operating limits.

## Requirements

- Python 3.14 (the project was initially set up with Python 3.14.2)
- Git (optional for local use)
- No third-party packages are required for the current working simulator and tests.

The wider planned stack includes pandas, NumPy, scikit-learn, Plotly, Streamlit, FastAPI, SQLAlchemy, MLflow, SHAP, pytest, Ruff, and Docker. Add and verify these in stages. On some Windows machines, Windows Application Control can block compiled NumPy DLLs even when installation succeeds; see `docs/windows_numpy_troubleshooting.md`.

## Quick start (Windows PowerShell)

From the repository folder:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m src.cli --machines 100 --steps 12 --output data/sample/sensor_readings.csv
```

If you already have a `.venv`, do not recreate it unnecessarily. Run the commands with its Python executable.

## Output

The CLI writes a CSV file with one row per machine per simulation step. With 100 machines and 12 steps, it produces 1,200 rows.

## Repository map

- `src/data/validation.py` — sensor-reading data model and validation
- `src/data/simulator.py` — reproducible synthetic machine fleet and sensor generator
- `src/data/export.py` — CSV export
- `src/cli.py` — command-line demonstration
- `tests/` — standard-library unit tests
- `config/settings.yaml` — documented starting configuration
- `docs/` — architecture, roadmap, data dictionary, and environment notes

## Development roadmap

1. Data ingestion, schemas, dataset provenance, and exploratory analysis.
2. Failure classification with leakage-aware splits, calibration, threshold selection, and cost-sensitive evaluation.
3. Anomaly detection with statistical baselines and Isolation Forest.
4. Separate RUL regression using a suitable degradation dataset such as NASA C-MAPSS; do not fabricate RUL labels from AI4I.
5. Explainability, maintenance prioritisation, and event history.
6. Streamlit product interface and FastAPI prediction service.
7. Persistence, MLflow tracking/registry, drift monitoring, tests, Docker, and CI.
8. Reproducible experiments, screenshots, limitations, and portfolio documentation.

## Important modelling principles

- AI4I 2020 is suitable for failure classification and failure-mode experiments; understand its label definitions and limitations.
- NASA C-MAPSS is a separate source for degradation/RUL work.
- Do not use post-failure or maintenance-after-the-event information as prediction-time features.
- Use time-aware validation when the data has temporal structure.
- Report precision, recall, F1, PR-AUC, ROC-AUC where appropriate, confusion matrices, calibration, and the selected decision threshold.
- Do not claim real-time factory deployment or industrial reliability from a synthetic demo.

## License and data

The code in this project is provided for portfolio and educational development. Check the terms of each external dataset before redistributing it. Do not commit secrets, private data, or large raw datasets.
