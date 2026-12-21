import unittest

from src.data.validation import SensorReading, validate_sensor_reading


class TestSensorValidation(unittest.TestCase):
    def setUp(self):
        self.valid_reading = SensorReading(
            machine_id="MACHINE_001",
            timestamp="2026-11-16T10:30:00",
            temperature_c=75.5,
            vibration_mm_s=3.2,
            pressure_bar=8.5,
            rotational_speed_rpm=1500,
            workload_pct=65,
            machine_age_hours=2500,
        )

    def test_valid_reading(self):
        self.assertEqual(validate_sensor_reading(self.valid_reading), [])

    def test_empty_machine_id(self):
        self.valid_reading.machine_id = ""
        self.assertIn(
            "Machine ID cannot be empty.",
            validate_sensor_reading(self.valid_reading),
        )

    def test_invalid_timestamp(self):
        self.valid_reading.timestamp = "not-a-date"
        self.assertIn(
            "Timestamp must be a valid ISO 8601 datetime.",
            validate_sensor_reading(self.valid_reading),
        )

    def test_negative_vibration(self):
        self.valid_reading.vibration_mm_s = -5
        self.assertTrue(
            any(
                "vibration_mm_s" in error
                for error in validate_sensor_reading(self.valid_reading)
            )
        )

    def test_invalid_workload(self):
        self.valid_reading.workload_pct = 150
        self.assertTrue(
            any(
                "workload_pct" in error
                for error in validate_sensor_reading(self.valid_reading)
            )
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
