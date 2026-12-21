"""Reproducible synthetic industrial machine and sensor simulator."""

import random
from dataclasses import dataclass
from datetime import datetime, timedelta

from src.data.validation import SensorReading


@dataclass
class MachineProfile:
    machine_id: str
    age_hours: float
    base_temperature: float
    base_vibration: float
    base_pressure: float
    base_rpm: float
    degradation_rate: float
    health_score: float


class IndustrialMachineSimulator:
    """Generate synthetic sensor readings for a fleet of virtual machines.

    The degradation equations are illustrative, not a validated physical model.
    """

    def __init__(
        self,
        number_of_machines: int = 100,
        sampling_interval_seconds: int = 5,
        random_seed: int = 42,
        start_time: datetime | None = None,
    ) -> None:
        if number_of_machines < 1:
            raise ValueError("At least one machine is required.")
        if sampling_interval_seconds < 1:
            raise ValueError("Sampling interval must be positive.")

        self.rng = random.Random(random_seed)
        self.sampling_interval = sampling_interval_seconds
        self.current_time = start_time or datetime.now()
        self.machines = self._create_fleet(number_of_machines)

    def _create_fleet(self, number_of_machines: int) -> list[MachineProfile]:
        fleet = []
        for index in range(1, number_of_machines + 1):
            fleet.append(
                MachineProfile(
                    machine_id=f"MACHINE_{index:03d}",
                    age_hours=self.rng.uniform(500, 30_000),
                    base_temperature=self.rng.uniform(45, 75),
                    base_vibration=self.rng.uniform(1.0, 3.5),
                    base_pressure=self.rng.uniform(5.0, 12.0),
                    base_rpm=self.rng.uniform(1200, 2400),
                    degradation_rate=self.rng.uniform(0.000001, 0.00001),
                    health_score=self.rng.uniform(0.75, 1.0),
                )
            )
        return fleet

    def _generate_machine_reading(
        self, machine: MachineProfile
    ) -> SensorReading:
        workload = self.rng.uniform(35, 95)
        degradation = 1 - machine.health_score

        temperature = (
            machine.base_temperature
            + workload * 0.12
            + degradation * 35
            + self.rng.gauss(0, 1.5)
        )
        vibration = (
            machine.base_vibration
            + degradation * 8
            + workload * 0.015
            + self.rng.gauss(0, 0.2)
        )
        pressure = (
            machine.base_pressure
            + workload * 0.01
            - degradation * 1.5
            + self.rng.gauss(0, 0.15)
        )
        rotational_speed = (
            machine.base_rpm * (0.7 + workload / 200)
            - degradation * 100
            + self.rng.gauss(0, 20)
        )

        return SensorReading(
            machine_id=machine.machine_id,
            timestamp=self.current_time.isoformat(),
            temperature_c=round(max(0, temperature), 2),
            vibration_mm_s=round(max(0, vibration), 3),
            pressure_bar=round(max(0, pressure), 3),
            rotational_speed_rpm=round(max(0, rotational_speed), 2),
            workload_pct=round(workload, 2),
            machine_age_hours=round(machine.age_hours, 2),
        )

    def generate_step(self) -> list[SensorReading]:
        """Generate one reading per machine and advance simulation time."""
        readings = []
        elapsed_hours = self.sampling_interval / 3600

        for machine in self.machines:
            readings.append(self._generate_machine_reading(machine))
            machine.age_hours += elapsed_hours
            machine.health_score = max(
                0.0,
                machine.health_score - machine.degradation_rate * elapsed_hours,
            )

        self.current_time += timedelta(seconds=self.sampling_interval)
        return readings

    def generate_batch(self, steps: int = 1) -> list[SensorReading]:
        """Generate readings across multiple simulation steps."""
        if steps < 1:
            raise ValueError("Steps must be at least 1.")
        return [
            reading
            for _ in range(steps)
            for reading in self.generate_step()
        ]
