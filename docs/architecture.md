# Architecture

## Current working vertical slice

```text
Synthetic fleet profiles
        |
        v
IndustrialMachineSimulator
        |
        v
SensorReading records
        |
        v
validate_sensor_reading
        |
        v
CSV export -> data/sample/
```

The simulator is deterministic when the same random seed and start time are supplied. It generates synthetic records; it does not connect to physical equipment.

## Target architecture

```text
Public datasets + synthetic simulator
                 |
          Ingestion / validation
                 |
          Feature engineering
                 |
      +----------+-----------+
      |          |           |
 Failure ML  Anomaly ML   RUL regression
      |          |           |
      +------ Explainability-+
                 |
       Maintenance decision engine
                 |
        SQL persistence / API
                 |
      Streamlit operations dashboard
                 |
       Monitoring / MLflow / CI
```

## Design boundaries

- Failure classification and RUL regression are separate tasks with separate label sources.
- The API should load a versioned model artifact rather than retrain during requests.
- The dashboard should call service functions/API rather than contain core model logic.
- Predictions, maintenance actions, and eventual outcomes should be persisted separately.
- Synthetic data must be visibly labelled in the UI and reports.
