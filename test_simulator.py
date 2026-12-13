
"""Tests for patient generation, queues, and ED simulation."""

import pytest

from patient import Patient, generate_patients
from scheduling import (
    FIFOQueue,
    PriorityQueue,
    DurationPriorityQueue
)
from simulator import (
    EmergencyDepartment,
    calculate_metrics,
    compare_strategies
)


def test_patient_generation():
    patients = generate_patients(100)

    assert len(patients) == 100
    assert len({p.patient_id for p in patients}) == 100

    for patient in patients:
        assert 1 <= patient.triage_level <= 5
        assert patient.arrival_time >= 0
        assert patient.treatment_duration > 0


def test_reproducibility():
    assert generate_patients(100, 42) == generate_patients(100, 42)


def test_invalid_patient():
    with pytest.raises(ValueError):
        Patient(1, 0, 6, 20)


def test_negative_patient_count():
    with pytest.raises(ValueError):
        generate_patients(-1)


def test_fifo_queue():
    queue = FIFOQueue()

    first = Patient(1, 0, 5, 30)
    second = Patient(2, 1, 1, 10)

    queue.add(first)
    queue.add(second)

    assert queue.pop() == first
    assert queue.pop() == second
    assert len(queue) == 0


def test_priority_queue():
    queue = PriorityQueue()

    low = Patient(1, 0, 5, 10)
    high = Patient(2, 1, 1, 60)

    queue.add(low)
    queue.add(high)

    assert queue.pop() == high
    assert queue.pop() == low


def test_priority_arrival_tiebreak():
    queue = PriorityQueue()

    first = Patient(1, 0, 2, 60)
    second = Patient(2, 5, 2, 10)

    queue.add(second)
    queue.add(first)

    assert queue.pop() == first


def test_duration_priority():
    queue = DurationPriorityQueue()

    long = Patient(1, 0, 2, 60)
    short = Patient(2, 1, 2, 10)

    queue.add(long)
    queue.add(short)

    assert queue.pop() == short
    assert queue.pop() == long


def test_duration_does_not_override_triage():
    queue = DurationPriorityQueue()

    urgent = Patient(1, 0, 1, 90)
    nonurgent = Patient(2, 0, 5, 10)

    queue.add(nonurgent)
    queue.add(urgent)

    assert queue.pop() == urgent


def test_empty_simulation():
    department = EmergencyDepartment(5, "FIFO")

    assert department.simulate([]) == []


def test_invalid_doctor_count():
    with pytest.raises(ValueError):
        EmergencyDepartment(0, "FIFO")


def test_invalid_strategy():
    with pytest.raises(ValueError):
        EmergencyDepartment(5, "Unknown")


def test_exact_waiting_time():
    patients = [
        Patient(1, 0, 3, 30),
        Patient(2, 10, 3, 20)
    ]

    department = EmergencyDepartment(1, "FIFO")
    results = department.simulate(patients)

    assert results[0]["waiting_time"] == 0
    assert results[1]["waiting_time"] == 20


def test_parallel_doctors():
    patients = [
        Patient(1, 0, 3, 30),
        Patient(2, 0, 3, 20)
    ]

    department = EmergencyDepartment(2, "FIFO")
    results = department.simulate(patients)

    assert all(r["waiting_time"] == 0 for r in results)


@pytest.mark.parametrize(
    "strategy",
    ["FIFO", "Priority", "Duration Priority"]
)
def test_all_patients_treated(strategy):
    patients = generate_patients(100)
    department = EmergencyDepartment(5, strategy)
    results = department.simulate(patients)

    assert len(results) == 100
    assert len({r["patient_id"] for r in results}) == 100

    for record in results:
        assert record["waiting_time"] >= 0
        assert record["start_time"] >= record["arrival_time"]
        assert record["end_time"] == (
            record["start_time"]
            + record["treatment_duration"]
        )


def test_no_overlapping_treatments():
    patients = generate_patients(100)
    department = EmergencyDepartment(5, "Priority")
    results = department.simulate(patients)

    for doctor_id in range(1, 6):
        records = sorted(
            [
                r for r in results
                if r["doctor_id"] == doctor_id
            ],
            key=lambda r: r["start_time"]
        )

        for previous, current in zip(records, records[1:]):
            assert previous["end_time"] <= current["start_time"]


def test_calculate_metrics():
    patients = [
        Patient(1, 0, 1, 30),
        Patient(2, 10, 2, 20)
    ]

    results = EmergencyDepartment(1, "FIFO").simulate(patients)
    metrics = calculate_metrics(results)

    assert metrics["total_patients"] == 2
    assert metrics["average_wait"] == 10
    assert metrics["maximum_wait"] == 20


def test_compare_strategies():
    patients = generate_patients(100)
    comparison = compare_strategies(patients, 5)

    assert len(comparison) == 3

    for result in comparison:
        assert result["total_patients"] == 100
        assert result["num_doctors"] == 5
