# 02 · Peak Temperature Stream (ByteDance, Medium) — monotonic deque
# Practice reconstruction. For each (timestamp, temperature) return the highest
# temperature in (timestamp - span, timestamp] among readings seen so far.
#
# clarify:
# order -> assume nondecreasing timestamps, positive span
# ties -> emit once per reading, keep the newest equal max

import heapq
from collections import deque


# T: O(n), S: O(w)  # w readings in the window
# core idea: the front holds the peak. Each reading enters and leaves at most once.
def peak_temperatures(readings, span):
    q = deque()  # (time, temp), hottest first
    out = []
    for time, temp in readings:
        # 1. Remove readings outside the window.
        cutoff = time - span
        while q and q[0][0] <= cutoff:
            q.popleft()

        # 2. A newer reading wins ties and expires no earlier.
        while q and q[-1][1] <= temp:
            q.pop()
        q.append((time, temp))
        out.append(q[0][1])
    return out


def test(label, readings, span, want):
    ok = peak_temperatures(readings, span) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("empty", [], 3, [])
    test("tie-expiry", [(1, 8), (2, 8), (4, 2), (5, 1)], 3, [8, 8, 8, 2])
    test("same-time", [(5, 1), (5, 9), (5, 4)], 3, [1, 9, 9])
    test("gap-negative", [(5, 9), (9, -2)], 3, [9, -2])


main()


# ==================== follow-up 1, 2, 3 ====================
# Use a span of k with timestamps 0, 1, ... for the last k readings.


# T: O(n), S: O(w)
# core idea: keep high decreasing and low increasing.
def temperature_ranges(readings, span):
    high = deque()
    low = deque()
    out = []
    for time, temp in readings:
        cutoff = time - span
        while high and high[0][0] <= cutoff:
            high.popleft()
        while low and low[0][0] <= cutoff:
            low.popleft()

        while high and high[-1][1] <= temp:
            high.pop()
        while low and low[-1][1] >= temp:
            low.pop()
        high.append((time, temp))
        low.append((time, temp))

        max_temp = high[0][1]
        min_temp = low[0][1]
        out.append(max_temp - min_temp)
    return out


# Lateness >= 0. No later timestamp may be below max_seen - lateness.
# Emit peaks in event-time order, keeping arrival order for equal times.
# T: O(n log b), S: O(w + b)  # b is the peak buffer size
# core idea: buffer late readings in a heap, then feed the deque in time order.
def peaks_with_lateness(readings, span, lateness):
    q = deque()  # (time, temp), hottest first
    pending = []  # (time, arrival index, temp)
    latest = float("-inf")
    out = []
    for idx in range(len(readings)):
        time, temp = readings[idx]
        if time < latest - lateness:
            raise ValueError("sample behind watermark")
        latest = max(latest, time)
        heapq.heappush(pending, (time, idx, temp))

        # Future readings cannot precede the watermark.
        watermark = latest - lateness
        if idx == len(readings) - 1:
            watermark = float("inf")  # flush all remaining readings

        while pending and pending[0][0] <= watermark:
            event_time, _, event_temp = heapq.heappop(pending)
            while q and q[0][0] <= event_time - span:
                q.popleft()
            while q and q[-1][1] <= event_temp:
                q.pop()
            q.append((event_time, event_temp))
            out.append(q[0][1])
    return out
