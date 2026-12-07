# 13 · Num of Intervals Covering Each Query Time (Cloudflare phone screen, 2024-05)
# like Meeting Rooms: given intervals [start, end) and a list of query times, return
# for each query how many intervals contain it. Times go up to 1e9, so brute force
# per query is too slow (statement reconstructed from a short report)
#
# clarify:
# ends -> half-open [start, end): a meeting ending at 10 does not cover time 10
# times up to 1e9 -> no array over the time axis; sort and binary search
# queries -> any order, repeats allowed; answers in the order given
# no intervals -> all zeros

from bisect import bisect_left, bisect_right, insort


# core idea: covering t = started at or before t, minus ended at or before t; each
# is one binary search in a sorted list
# T: O((n + q) log n), S: O(n)
def cover_counts(intervals, queries):
    # starts / ends = all start times / all end times, each sorted on its own
    starts = []
    ends = []
    for start, end in intervals:
        starts.append(start)
        ends.append(end)
    starts.sort()
    ends.sort()

    res = []
    for t in queries:
        began = bisect_right(starts, t)
        ended = bisect_right(ends, t)
        res.append(began - ended)
    return res


# ==================== follow-up 1 ====================
# closed ends [start, end] -> ended = bisect_left(ends, t)

# [start, end]: an interval ending at t still covers t, so count only ends < t
def cover_counts_closed(intervals, queries):
    starts = sorted([start for start, _ in intervals])
    ends = sorted([end for _, end in intervals])
    res = []
    for t in queries:
        res.append(bisect_right(starts, t) - bisect_left(ends, t))
    return res


# ==================== follow-up 2 ====================
# queries sorted or offline -> sweep: +1 / -1 events merged with the queries

# offline: sort the +1 / -1 events and the queries, then one sweep
# T: O((n + q) log(n + q)), S: O(n + q)
def cover_counts_sweep(intervals, queries):
    # (time, +1 at a start / -1 at an end)
    events = []
    for start, end in intervals:
        events.append((start, 1))
        events.append((end, -1))
    events.sort()
    # query idxs in time order; answers go back to the original positions
    order = sorted(range(len(queries)), key=lambda i: queries[i])
    res = [0] * len(queries)
    cur = 0
    e = 0
    for i in order:
        t = queries[i]
        # apply every event at or before t; an end at t applies too (half-open)
        while e < len(events) and events[e][0] <= t:
            cur += events[e][1]
            e += 1
        res[i] = cur
    return res


# ==================== follow-up 3 ====================
# intervals arrive online -> insort into both lists (O(n) each), or a Fenwick tree

# intervals added between queries; insort shifts the list, O(n) per add. A Fenwick
# tree over the compressed times makes both O(log n) when all times are known first
class CoverCounter:
    def __init__(self):
        # sorted start times / sorted end times of the intervals added so far
        self.starts = []
        self.ends = []

    def add(self, start, end):
        insort(self.starts, start)
        insort(self.ends, end)

    def count(self, t):
        return bisect_right(self.starts, t) - bisect_right(self.ends, t)


# ==================== follow-up 4 ====================
# which intervals, not how many -> interval tree; or sort by start, scan while <= t

# the covering intervals themselves; by_start is sorted once by the caller
# T: O(intervals that start at or before t) per query
def covering(by_start, t):
    out = []
    for start, end in by_start:
        # every later interval starts after t
        if start > t:
            break
        if end > t:
            out.append([start, end])
    return out


# ==================== follow-up 5 ====================
# max overlap at any time (LC 253) -> sweep +1 / -1 and track the running max

# T: O(n log n), S: O(n)
def max_overlap(intervals):
    events = []
    for start, end in intervals:
        events.append((start, 1))
        events.append((end, -1))
    # at the same time -1 sorts before +1: [1, 10) and [10, 20) never overlap
    events.sort()
    cur = 0
    best = 0
    for _, delta in events:
        cur += delta
        best = max(best, cur)
    return best


# ==================== follow-up 6 ====================
# hand-written bisect_right -> lo, hi = 0, len; move lo while arr[mid] <= t

# first idx whose value is > t, in [0, len(arr)]
def bisect_right_manual(arr, t):
    lo = 0
    hi = len(arr)
    while lo < hi:
        mid = (lo + hi) // 2
        if arr[mid] <= t:
            lo = mid + 1
        else:
            hi = mid
    return lo


# ==================== tests ====================


def test(label, intervals, queries, want):
    print(label, "PASS" if cover_counts(intervals, queries) == want else "FAIL")


def main():
    test("two-overlapping", [[1, 5], [3, 8]], [0, 1, 3, 5, 8], [0, 1, 2, 1, 0])
    test("start-is-closed", [[1, 10]], [1], [1])
    test("end-is-open", [[1, 10]], [10], [0])
    test("same-interval-twice", [[2, 4], [2, 4]], [3], [2])
    test("nested", [[1, 10], [2, 3], [4, 6]], [2, 5, 9], [2, 2, 1])
    test("queries-unsorted-repeated", [[1, 5]], [7, 2, 2], [0, 1, 1])
    test("no-intervals", [], [5], [0])
    test("no-queries", [[1, 5]], [], [])
    test("large-times", [[0, 1000000000]], [999999999], [1])


main()

# follow-up:
# 1. closed ends [start, end] -> ended = bisect_left(ends, t)
# 2. queries sorted or offline -> sweep: +1 / -1 events merged with the queries
# 3. intervals arrive online -> insort into both lists (O(n) each), or a Fenwick tree
# 4. which intervals, not how many -> interval tree; or sort by start, scan while <= t
# 5. max overlap at any time (LC 253) -> sweep +1 / -1 and track the running max
# 6. hand-written bisect_right -> lo, hi = 0, len; move lo while arr[mid] <= t
