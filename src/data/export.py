"""Export sensor readings to CSV without third-party dependencies."""

import csv
from collections.abc import Iterable
from pathlib import Path

from src.data.validation import SensorReading


def export_readings_csv(
    readings: Iterable[SensorReading], output_path: str | Path
) -> Path:
    """Write readings to CSV and return the resolved output path."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "machine_id",
        "timestamp",
        "temperature_c",
        "vibration_mm_s",
        "pressure_bar",
        "rotational_speed_rpm",
        "workload_pct",
        "machine_age_hours",
    ]

    with path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()
        for reading in readings:
            writer.writerow(reading.to_dict())

    return path.resolve()
