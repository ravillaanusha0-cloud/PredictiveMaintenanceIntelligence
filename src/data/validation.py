"""Validation primitives for synthetic industrial sensor readings."""

from dataclasses import asdict, dataclass
from datetime import datetime
from math import isfinite
from typing import Any


@dataclass
class SensorReading:
    machine_id: str
    timestamp: str
    temperature_c: float
    vibration_mm_s: float
    pressure_bar: float
    rotational_speed_rpm: float
    workload_pct: float
    machine_age_hours: float

    def to_dict(self) -> dict[str, Any]:
        """Return a plain dictionary suitable for CSV/JSON serialization."""
        return asdict(self)


DEFAULT_RANGES: dict[str, tuple[float, float]] = {
    "vibration_mm_s": (0, 100),
    "pressure_bar": (0, 1000),
    "rotational_speed_rpm": (0, 100000),
    "workload_pct": (0, 100),
    "machine_age_hours": (0, 1_000_000),
}


def validate_sensor_reading(
    reading: SensorReading,
    ranges: dict[str, tuple[float, float]] | None = None,
) -> list[str]:
    """Return validation errors; an empty list means the reading passed."""
    errors: list[str] = []

    if not isinstance(reading.machine_id, str) or not reading.machine_id.strip():
        errors.append("Machine ID cannot be empty.")

    try:
        if not isinstance(reading.timestamp, str):
            raise TypeError
        datetime.fromisoformat(reading.timestamp)
    except (TypeError, ValueError):
        errors.append("Timestamp must be a valid ISO 8601 datetime.")

    numeric_fields = {
        "temperature_c": reading.temperature_c,
        "vibration_mm_s": reading.vibration_mm_s,
        "pressure_bar": reading.pressure_bar,
        "rotational_speed_rpm": reading.rotational_speed_rpm,
        "workload_pct": reading.workload_pct,
        "machine_age_hours": reading.machine_age_hours,
    }

    for field_name, value in numeric_fields.items():
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            errors.append(f"{field_name} must be numeric.")
        elif not isfinite(value):
            errors.append(f"{field_name} must be finite.")

    for field_name, (minimum, maximum) in (ranges or DEFAULT_RANGES).items():
        value = numeric_fields.get(field_name)
        if (
            isinstance(value, (int, float))
            and not isinstance(value, bool)
            and isfinite(value)
            and not minimum <= value <= maximum
        ):
            errors.append(
                f"{field_name} must be between {minimum} and {maximum}."
            )

    return errors
