
# Emergency Department Patient Prioritization Simulator

## 1. System Claims

This project simulates patient scheduling in an emergency
department using three different strategies:

- First-In, First-Out (FIFO)
- Triage-based Priority Queue
- Priority Queue with Treatment Duration

The purpose is to explore how patient prioritization and
physician availability affect waiting times and throughput.

The system accepts the number of patients, number of doctors,
and a random seed as inputs.

The outputs include average waiting time, maximum waiting
time, average waiting time for high-acuity patients,
throughput, and individual treatment records.

The Streamlit interface allows users to explore patient data,
compare scheduling strategies, and analyze different ED sizes.

## 2. Data Contract

The project uses synthetic patient data generated in Python.
The use of simulated data was approved by the instructor
during the pre-proposal stage.

Each patient record contains:

| Field | Type | Description |
|---|---|---|
| patient_id | Integer | Unique positive patient identifier |
| arrival_time | Integer | Arrival time in minutes |
| triage_level | Integer | Priority level from 1 to 5 |
| treatment_duration | Integer | Treatment duration in minutes |

A triage level of 1 represents the highest urgency,
while level 5 represents the lowest urgency.

The generator uses the following assumptions:

- Time between arrivals ranges from 1 to 10 minutes.
- Treatment duration ranges from 10 to 90 minutes.
- Triage levels are generated using predefined probabilities.
- Patient IDs are unique.
- All generated records contain the required fields.
- The same random seed produces the same patient records.

No external data cleaning is required. Patient records
are validated when created and sorted by arrival time
before simulation.

These assumptions are illustrative and are not based on
a validated clinical dataset.

## 3. Data Structures and Algorithms Decision

The project uses a deque for FIFO scheduling and binary
heaps for both priority-based scheduling strategies.

FIFO processes patients in arrival order without
considering clinical urgency.

The standard priority queue uses triage level as the
primary sorting criterion and arrival time as the
secondary criterion.

The duration-based priority queue considers treatment
duration before arrival time when patients have the
same triage level.

An alternative implementation would use an unsorted
Python list and search for the highest-priority patient
whenever a doctor becomes available.

### Time Complexity

Let n represent the number of waiting patients.

| Operation | FIFO Deque | Binary Heap | Unsorted List |
|---|---|---|---|
| Insert | O(1) | O(log n) | O(1) amortized |
| Remove next patient | O(1) | O(log n) | O(n) |
| Space complexity | O(n) | O(n) | O(n) |

The binary heap provides more efficient priority-based
removal when many patients are waiting.

For example, when two patients have the same triage
level but different treatment durations, the duration-based
queue selects the patient with the shorter treatment.

However, treatment duration never overrides triage level.

A separate binary heap tracks physician availability.
Selecting and updating a physician takes O(log d),
where d is the number of doctors.

The simulation initially sorts patients by arrival time,
which takes O(N log N), where N is the total patient count.

## 4. Falsification Line

The system fails its specification if the duration-based
priority queue selects a lower-acuity patient before a
higher-acuity patient when both are waiting, solely because
the lower-acuity patient has a shorter treatment duration.

This condition is tested by
test_duration_does_not_override_triage in test_simulator.py.

## Limitations

- The simulation uses synthetic rather than real patient data.
- Treatment durations are assumed to be known in advance.
- Treatment cannot be interrupted once it begins.
- Doctors are assumed to have equivalent capabilities.
- ED size is represented only by the number of doctors.
- The system does not model changes in patient condition.
- The results are intended for educational purposes and
  are not validated for clinical decision-making.
