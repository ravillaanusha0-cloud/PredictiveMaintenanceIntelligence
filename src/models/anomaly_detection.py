
import pandas as pd

SENSOR_FEATURES = [
    "temperature_c",
    "vibration_mm_s",
    "pressure_bar",
    "rotational_speed_rpm",
    "workload_pct",
]


def detect_anomalies(
    data: pd.DataFrame,
    contamination: float = 0.03,
    random_state: int = 42,
) -> pd.DataFrame:

    if not 0 < contamination < 0.5:
        raise ValueError("Contamination must be between 0 and 0.5")

    if data.empty:
        raise ValueError("Dataset cannot be empty")

    missing = [col for col in SENSOR_FEATURES if col not in data.columns]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    features = data[SENSOR_FEATURES].apply(
        pd.to_numeric, errors="coerce"
    )

    if features.isna().any().any():
        raise ValueError("Missing or invalid sensor values")

    # Robust statistical anomaly detection using median and MAD.
    median = features.median()
    mad = (features - median).abs().median()

    # Avoid division by zero for constant sensor columns.
    mad = mad.replace(0, 1e-9)

    robust_scores = 0.6745 * (features - median).abs() / mad
    anomaly_scores = robust_scores.max(axis=1)

    threshold = anomaly_scores.quantile(1 - contamination)

    result = data.copy()
    result["anomaly_score"] = anomaly_scores
    result["anomaly_label"] = 1
    result.loc[anomaly_scores >= threshold, "anomaly_label"] = -1

    return result
