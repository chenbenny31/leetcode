"""
return the highest temp in (timestamp-span, timestamp] for each (timestamp, temperature) readings so far

clarify:
    order -> assume non-decre timestamps, positive span
    on tie -> emit once keep the new equal one
"""
import heapq
from collections import deque

# mono-queue, decre temps
# T: O(n), S: O(w), w=readings-in-window
def peak_temperatures(readings, span):
    q = deque()
    out = []
    for time, temp in readings:
        while q and q[0][0] <= time - span:
            q.popleft()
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

# return max-temp - min-temp -> two mono-queue, high (decre) and low (incre)
# watermark -> min-heap to store arrv order, mono-queue to maintain max-val
