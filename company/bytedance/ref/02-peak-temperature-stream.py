# 02 · Peak Temperature Stream (ByteDance, Medium) — monotonic deque
# Practice reconstruction. For each (timestamp, temperature) return the highest
# temperature in (timestamp - span, timestamp] among readings seen so far.
#
# clarify:
# order -> assume nondecreasing timestamps, positive span
# ties -> emit once per reading, keep the newest equal max

import heapq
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


# ==================== follow-up 1, 2, 3 ====================
# Use a span of k with timestamps 0, 1, ... for the last k readings.


# core idea: negating temperatures turns the second maximum into a minimum.
# T: O(n), S: O(w) for w samples in the window
def temperature_ranges(readings, span):
    high = PeakTemperature(span)
    low = PeakTemperature(span)
    out = []
    for time, temp in readings:
        out.append(high.record(time, temp) + low.record(time, -temp))
    return out


# Lateness >= 0. No later timestamp may be below max_seen - lateness.
# Emit peaks in event-time order, keeping arrival order for equal times.
# T: O(n log(b + 2)), S: O(w + b) for b buffered readings
def peaks_with_lateness(readings, span, lateness):
    peak = PeakTemperature(span)
    pending = []
    latest = float("-inf")
    out = []
    for idx, (time, temp) in enumerate(readings):
        if time < latest - lateness:
            raise ValueError("sample behind watermark")
        latest = max(latest, time)
        heapq.heappush(pending, (time, idx, temp))
        while pending and pending[0][0] <= latest - lateness:
            stamp, _, value = heapq.heappop(pending)
            out.append(peak.record(stamp, value))
    while pending:
        stamp, _, value = heapq.heappop(pending)
        out.append(peak.record(stamp, value))
    return out
