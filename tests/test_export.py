import csv
import tempfile
import unittest
from datetime import datetime
from pathlib import Path

from src.data.export import export_readings_csv
from src.data.simulator import IndustrialMachineSimulator


class TestCsvExport(unittest.TestCase):
    def test_exports_header_and_expected_rows(self):
        simulator = IndustrialMachineSimulator(
            number_of_machines=3,
            random_seed=5,
            start_time=datetime(2026, 12, 21),
        )
        readings = simulator.generate_batch(steps=2)

        with tempfile.TemporaryDirectory() as temporary_directory:
            output = Path(temporary_directory) / "nested" / "readings.csv"
            returned_path = export_readings_csv(readings, output)

            self.assertTrue(returned_path.exists())
            with returned_path.open(encoding="utf-8", newline="") as csv_file:
                rows = list(csv.DictReader(csv_file))

            self.assertEqual(len(rows), 6)
            self.assertIn("machine_id", rows[0])
            self.assertIn("temperature_c", rows[0])


if __name__ == "__main__":
    unittest.main(verbosity=2)
