
import unittest

import pandas as pd

from src.models.anomaly_detection import detect_anomalies


class TestAnomalyDetection(unittest.TestCase):

    def setUp(self):
        self.data = pd.DataFrame({
            "temperature_c": [60, 61, 59, 62, 60, 61, 60, 62, 59, 180],
            "vibration_mm_s": [1, 1.1, .9, 1, 1.1, 1, .9, 1.1, 1, 9],
            "pressure_bar": [5, 5.1, 4.9, 5, 5.1, 5, 4.9, 5.1, 5, 12],
            "rotational_speed_rpm": [
    1500, 1510, 1490, 1500, 1510,
    1500, 1490, 1510, 1500, 4000
],
            "workload_pct": [50, 51, 49, 50, 51, 50, 49, 51, 50, 100],
        })

    def test_model_returns_labels(self):
        result = detect_anomalies(self.data, contamination=0.1)
        self.assertIn("anomaly_label", result.columns)

    def test_model_returns_scores(self):
        result = detect_anomalies(self.data, contamination=0.1)
        self.assertIn("anomaly_score", result.columns)

    def test_invalid_contamination(self):
        with self.assertRaises(ValueError):
            detect_anomalies(self.data, contamination=0)

    def test_empty_dataset(self):
        with self.assertRaises(ValueError):
            detect_anomalies(self.data.iloc[0:0])

    def test_missing_column(self):
        broken = self.data.drop(columns=["temperature_c"])
        with self.assertRaises(ValueError):
            detect_anomalies(broken)


if __name__ == "__main__":
    unittest.main()
