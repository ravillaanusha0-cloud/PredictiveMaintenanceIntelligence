# Predictive Maintenance Intelligence

A Python and Streamlit dashboard for monitoring machine sensor data and flagging unusual readings. All data is **synthetic**.

## Features

- Sensor simulator for temperature, vibration, pressure, rotational speed, workload and machine age
- Data validation and CSV export from the command line
- Statistical anomaly detection using the median and Median Absolute Deviation (MAD)
- Streamlit dashboard with Plotly charts:
  - Fleet overview
  - Individual machine monitoring
  - Anomaly detection
  - Dataset view
- 18 unit tests

## How anomaly detection works

1. For each of the five sensor columns (all except machine age), a robust z-score is calculated: `0.6745 × |value − median| / MAD`.
2. A reading's anomaly score is its highest score across the five sensors.
3. Readings at or above the score quantile set by `contamination` (default 3%) are flagged.

This flags the most unusual readings in a dataset. It does not predict machine failure.

## Sample data

The included dataset has 1,200 readings from 100 simulated machines (12 readings each). With the default setting, 36 readings are flagged.

## Run it

```bash
git clone https://github.com/ravillaanusha0-cloud/PredictiveMaintenanceIntelligence.git
cd PredictiveMaintenanceIntelligence
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS or Linux
pip install -r requirements.txt
streamlit run Dashboard/app.py
```

Generate new sample data:

```bash
python -m src.cli --machines 100 --steps 12 --output data/sample/sensor_readings.csv
```

Run the tests:

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
Dashboard/app.py                  Streamlit dashboard
src/data/simulator.py             Synthetic sensor generator
src/data/validation.py            Reading validation
src/data/export.py                CSV export
src/models/anomaly_detection.py   Median and MAD anomaly detection
src/cli.py                        Command-line data generation
tests/                            Unit tests
docs/                             Project notes
```

## Limitations

- The data and degradation rules are illustrative, not calibrated to real machines.
- The share of flagged readings is set in advance, so some readings are flagged even in healthy data.
- There is no labelled failure data, so detection accuracy has not been measured.
- This is a portfolio project, not a safety system.

## Possible next steps

- Failure classification on a labelled dataset
- Comparison with Isolation Forest
