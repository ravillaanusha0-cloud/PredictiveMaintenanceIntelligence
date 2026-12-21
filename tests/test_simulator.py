import unittest
from datetime import datetime

from src.data.simulator import IndustrialMachineSimulator
from src.data.validation import validate_sensor_reading


class TestIndustrialMachineSimulator(unittest.TestCase):
    def make_simulator(self, seed=42):
        return IndustrialMachineSimulator(
            number_of_machines=10,
            sampling_interval_seconds=5,
            random_seed=seed,
            start_time=datetime(2026, 12, 21, 10, 0, 0),
        )

    def test_generates_one_reading_per_machine(self):
        readings = self.make_simulator().generate_step()
        self.assertEqual(len(readings), 10)

    def test_batch_row_count(self):
        readings = self.make_simulator().generate_batch(steps=4)
        self.assertEqual(len(readings), 40)

    def test_machine_ids_are_unique_per_step(self):
        readings = self.make_simulator().generate_step()
        self.assertEqual(len({r.machine_id for r in readings}), 10)

    def test_generated_readings_pass_validation(self):
        readings = self.make_simulator().generate_batch(steps=3)
        self.assertTrue(
            all(not validate_sensor_reading(r) for r in readings)
        )

    def test_seed_reproduces_sensor_values(self):
        first = self.make_simulator(seed=7).generate_step()
        second = self.make_simulator(seed=7).generate_step()
        self.assertEqual(
            [r.to_dict() for r in first],
            [r.to_dict() for r in second],
        )

    def test_rejects_zero_machines(self):
        with self.assertRaises(ValueError):
            IndustrialMachineSimulator(number_of_machines=0)

    def test_rejects_zero_steps(self):
        with self.assertRaises(ValueError):
            self.make_simulator().generate_batch(steps=0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
