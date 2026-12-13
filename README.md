
# Emergency Department Patient Prioritization Simulator

SI 507 Capstone Project

Author: Nurbakyt Issakhan

## Project Overview

This project explores how different patient scheduling
strategies affect waiting times and throughput in an
emergency department.

The simulation uses synthetic patient data and compares
three scheduling strategies:

- First-In, First-Out (FIFO)
- Triage-based Priority Queue
- Priority Queue with Treatment Duration

The project also explores how physician availability
affects the performance of these strategies.

## Installation

Clone the repository:

```bash
git clone https://github.com/Nurbakyt1998/ED-Patient-Prioritization.git
cd ED-Patient-Prioritization
```

Install the required dependencies:

```bash
python3 -m pip install -r requirements.txt
```

## Data

No external dataset is required.

Synthetic patient records are generated automatically
by the application using patient.py.

To generate and display 100 patient records:

```bash
python3 -c "from patient import generate_patients; print(generate_patients(100))"
```

Each record includes a patient ID, arrival time,
triage level, and treatment duration.

The same random seed produces reproducible data.

## Run the Simulation

```bash
python3 simulator.py
```

This compares all three scheduling strategies using
100 patients and ED sizes of 2, 5, and 10 doctors.

## Run the Tests

```bash
python3 -m pytest test_simulator.py -v
```

The test suite contains 20 tests covering patient
generation, scheduling algorithms, simulation logic,
and performance metrics.

## Launch the Dashboard

```bash
python3 -m streamlit run app.py
```

Open http://localhost:8501 in a web browser.

## Dashboard Features

### Patient Data

- Explore synthetic patient records.
- Filter patients by triage level.
- View patient distributions.
- Download patient data as CSV.

### Strategy Comparison

- Compare average and maximum waiting times.
- Explore high-acuity patient waiting times.
- Compare waiting times across triage levels.
- Review individual treatment records.

### ED Size Analysis

- Compare different numbers of doctors.
- Explore the impact of physician availability.
- Evaluate the effect of treatment duration
  on scheduling performance.

## Project Structure

| File | Purpose |
|---|---|
| patient.py | Patient model and synthetic data generation |
| scheduling.py | Scheduling queues and algorithms |
| simulator.py | ED simulation and performance metrics |
| app.py | Interactive Streamlit dashboard |
| test_simulator.py | Automated pytest tests |
| requirements.txt | Python dependencies |
| SPEC.md | System specification and algorithm decisions |
| AI_LOG.md | Documentation of AI assistance |
| README.md | Project overview and instructions |

## Technologies

- Python
- heapq
- collections.deque
- Pandas
- Streamlit
- Pytest

## Limitations

The project uses synthetic data and simplified
assumptions about emergency department operations.

The simulation is intended for educational purposes
and is not validated for clinical decision-making.
