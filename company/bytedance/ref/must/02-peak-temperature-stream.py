# 02 · Peak Temperature Stream (ByteDance, Medium) — monotonic deque
# Practice reconstruction. For each (timestamp, temperature) return the highest
# temperature in (timestamp - span, timestamp] among readings seen so far.
#
# clarify:
# order -> assume nondecreasing timestamps, positive span
# ties -> emit once per reading, keep the newest equal max

from collections import deque


# core idea: discard expired fronts and dominated backs. Each reading leaves once.
# T: O(1 amortized per reading), S: O(w readings in the window)
class PeakTemperature:
    def __init__(self, span):
        self.span = span
        # candidates in decreasing temperature order
        self.q = deque()

    def record(self, time, temp):
        while self.q and self.q[0][0] <= time - self.span:
            self.q.popleft()
        while self.q and self.q[-1][1] <= temp:
            self.q.pop()
        self.q.append((time, temp))
        return self.q[0][1]


def main():
    peak = PeakTemperature(3)
    print("first-8", peak.record(1, 8))
    print("tie-8", peak.record(2, 8))
    print("still-8", peak.record(4, 2))
    print("expired-2", peak.record(5, 1))
    print("same-time-9", peak.record(5, 9))
    print("gap-negative", peak.record(9, -2))


main()

# follow-up:
# 1. max minus min -> maintain a second increasing deque
# 2. last k readings (LC 239) -> use the reading idx as time and span k
# 3. bounded lateness -> buffer in a min-heap until the watermark passes
