
"""Emergency department simulation and performance analysis."""

import heapq
from statistics import mean

from patient import generate_patients
from scheduling import (
    FIFOQueue,
    PriorityQueue,
    DurationPriorityQueue
)


STRATEGIES = {
    "FIFO": FIFOQueue,
    "Priority": PriorityQueue,
    "Duration Priority": DurationPriorityQueue
}


class EmergencyDepartment:
    """Simulate patient scheduling with multiple physicians.

    Invariants:
        The number of physicians must be positive.
        The scheduling strategy must be supported.
        Patients cannot start treatment before arrival.
        Each physician treats one patient at a time.
    """

    def __init__(self, num_doctors=5, strategy="FIFO"):
        if num_doctors <= 0:
            raise ValueError("Number of doctors must be positive")

        if strategy not in STRATEGIES:
            raise ValueError("Invalid scheduling strategy")

        self.num_doctors = num_doctors
        self.strategy = strategy

    def simulate(self, patients):
        """Return treatment records for all patients."""

        patients = sorted(
            patients,
            key=lambda p: (p.arrival_time, p.patient_id)
        )

        if len({p.patient_id for p in patients}) != len(patients):
            raise ValueError("Patient IDs must be unique")

        waiting_queue = STRATEGIES[self.strategy]()

        doctors = [
            (0, doctor_id)
            for doctor_id in range(1, self.num_doctors + 1)
        ]

        heapq.heapify(doctors)

        results = []
        patient_index = 0
        current_time = 0

        while patient_index < len(patients) or len(waiting_queue):

            available_time, doctor_id = heapq.heappop(doctors)

            current_time = max(current_time, available_time)

            if len(waiting_queue) == 0:
                current_time = max(
                    current_time,
                    patients[patient_index].arrival_time
                )

            while (
                patient_index < len(patients)
                and patients[patient_index].arrival_time <= current_time
            ):
                waiting_queue.add(patients[patient_index])
                patient_index += 1

            patient = waiting_queue.pop()

            start_time = current_time
            end_time = start_time + patient.treatment_duration
            waiting_time = start_time - patient.arrival_time

            results.append({
                "patient_id": patient.patient_id,
                "triage_level": patient.triage_level,
                "arrival_time": patient.arrival_time,
                "treatment_duration": patient.treatment_duration,
                "start_time": start_time,
                "end_time": end_time,
                "waiting_time": waiting_time,
                "doctor_id": doctor_id,
                "strategy": self.strategy
            })

            heapq.heappush(doctors, (end_time, doctor_id))

        return results


def calculate_metrics(results):
    """Calculate waiting times and treatment throughput."""

    if not results:
        return {
            "total_patients": 0,
            "average_wait": 0,
            "maximum_wait": 0,
            "average_urgent_wait": 0,
            "throughput": 0
        }

    waiting_times = [
        record["waiting_time"] for record in results
    ]

    urgent_waits = [
        record["waiting_time"]
        for record in results
        if record["triage_level"] <= 2
    ]

    total_time = (
        max(record["end_time"] for record in results)
        - min(record["arrival_time"] for record in results)
    )

    return {
        "total_patients": len(results),
        "average_wait": round(mean(waiting_times), 2),
        "maximum_wait": max(waiting_times),
        "average_urgent_wait": (
            round(mean(urgent_waits), 2)
            if urgent_waits else 0
        ),
        "throughput": round(len(results) / total_time * 60, 2)
    }


def compare_strategies(patients, num_doctors=5):
    """Compare all scheduling strategies on the same patients."""

    comparison = []

    for strategy in STRATEGIES:
        department = EmergencyDepartment(num_doctors, strategy)
        results = department.simulate(patients)
        metrics = calculate_metrics(results)

        comparison.append({
            "strategy": strategy,
            "num_doctors": num_doctors,
            **metrics
        })

    return comparison


if __name__ == "__main__":
    patients = generate_patients(100)

    print("Emergency Department Simulation")
    print(f"Total patients: {len(patients)}")

    for num_doctors in [2, 5, 10]:
        print(f"\nNumber of doctors: {num_doctors}")
        print("-" * 50)

        for result in compare_strategies(patients, num_doctors):
            print(f"Strategy: {result['strategy']}")
            print(f"Average wait: {result['average_wait']} min")
            print(f"Maximum wait: {result['maximum_wait']} min")
            print(f"Urgent patient wait: {result['average_urgent_wait']} min")
            print(f"Throughput: {result['throughput']} patients/hour")
            print()
