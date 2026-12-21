"""Command-line entry point for the synthetic sensor simulator."""

import argparse
from datetime import datetime, timezone

from src.data.export import export_readings_csv
from src.data.simulator import IndustrialMachineSimulator
from src.data.validation import validate_sensor_reading


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate synthetic industrial machine sensor readings."
    )
    parser.add_argument("--machines", type=int, default=100)
    parser.add_argument("--steps", type=int, default=12)
    parser.add_argument("--interval", type=int, default=5)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument(
        "--output", default="data/sample/sensor_readings.csv"
    )
    args = parser.parse_args()

    simulator = IndustrialMachineSimulator(
        number_of_machines=args.machines,
        sampling_interval_seconds=args.interval,
        random_seed=args.seed,
        start_time=datetime.now(timezone.utc).replace(tzinfo=None),
    )
    readings = simulator.generate_batch(args.steps)

    invalid = [
        (reading.machine_id, errors)
        for reading in readings
        if (errors := validate_sensor_reading(reading))
    ]
    if invalid:
        raise SystemExit(f"Validation failed for generated readings: {invalid[:5]}")

    output = export_readings_csv(readings, args.output)
    print(f"Machines: {args.machines}")
    print(f"Steps: {args.steps}")
    print(f"Rows exported: {len(readings)}")
    print(f"Output: {output}")
    print("All generated readings passed the configured validation checks.")


if __name__ == "__main__":
    main()
