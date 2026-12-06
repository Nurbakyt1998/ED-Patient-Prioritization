
import random
from dataclasses import dataclass


@dataclass
class Patient:
    patient_id: int
    arrival_time: int
    triage_level: int
    treatment_duration: int


def generate_patients(num_patients=100, seed=42):
    random.seed(seed)
    patients = []
    arrival_time = 0

    for i in range(num_patients):
        arrival_time += random.randint(1, 10)

        triage_level = random.choices(
            [1, 2, 3, 4, 5],
            weights=[5, 15, 40, 30, 10]
        )[0]

        treatment_duration = random.randint(10, 90)

        patient = Patient(
            patient_id=i + 1,
            arrival_time=arrival_time,
            triage_level=triage_level,
            treatment_duration=treatment_duration
        )

        patients.append(patient)

    return patients


if __name__ == "__main__":
    patients = generate_patients(100)

    print("Emergency Department Patient Simulator")
    print(f"Generated {len(patients)} synthetic patient records.")
    print("\nFirst 5 patients:")

    for patient in patients[:5]:
        print(patient)
