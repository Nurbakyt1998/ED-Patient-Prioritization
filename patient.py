
"""Patient model and synthetic data generation."""

import random
from dataclasses import dataclass


@dataclass(frozen=True)
class Patient:
    """Represent a synthetic emergency department patient.

    Invariants:
        patient_id must be positive.
        arrival_time must be non-negative.
        triage_level must be between 1 and 5.
        treatment_duration must be positive.
    """

    patient_id: int
    arrival_time: int
    triage_level: int
    treatment_duration: int

    def __post_init__(self):
        if self.patient_id <= 0:
            raise ValueError("Invalid patient ID")

        if self.arrival_time < 0:
            raise ValueError("Invalid arrival time")

        if not 1 <= self.triage_level <= 5:
            raise ValueError("Invalid triage level")

        if self.treatment_duration <= 0:
            raise ValueError("Invalid treatment duration")


def generate_patients(num_patients=100, seed=42):
    """Generate reproducible synthetic patient records."""

    if num_patients < 0:
        raise ValueError("Patient count cannot be negative")

    rng = random.Random(seed)
    patients = []
    arrival_time = 0

    for i in range(num_patients):
        arrival_time += rng.randint(1, 10)

        triage_level = rng.choices(
            [1, 2, 3, 4, 5],
            weights=[5, 15, 40, 30, 10]
        )[0]

        treatment_duration = rng.randint(10, 90)

        patients.append(
            Patient(
                patient_id=i + 1,
                arrival_time=arrival_time,
                triage_level=triage_level,
                treatment_duration=treatment_duration
            )
        )

    return patients
