
"""Patient scheduling queues for the ED simulation."""

import heapq
from collections import deque


class FIFOQueue:
    """Serve patients in their order of arrival."""

    def __init__(self):
        self.queue = deque()

    def add(self, patient):
        self.queue.append(patient)

    def pop(self):
        return self.queue.popleft()

    def __len__(self):
        return len(self.queue)


class PriorityQueue:
    """Serve patients by triage level, then arrival time."""

    def __init__(self):
        self.queue = []

    def add(self, patient):
        heapq.heappush(
            self.queue,
            (
                patient.triage_level,
                patient.arrival_time,
                patient.patient_id,
                patient
            )
        )

    def pop(self):
        return heapq.heappop(self.queue)[-1]

    def __len__(self):
        return len(self.queue)


class DurationPriorityQueue:
    """Serve patients by triage level, then treatment duration."""

    def __init__(self):
        self.queue = []

    def add(self, patient):
        heapq.heappush(
            self.queue,
            (
                patient.triage_level,
                patient.treatment_duration,
                patient.arrival_time,
                patient.patient_id,
                patient
            )
        )

    def pop(self):
        return heapq.heappop(self.queue)[-1]

    def __len__(self):
        return len(self.queue)
