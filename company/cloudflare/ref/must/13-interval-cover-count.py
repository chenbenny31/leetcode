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

from bisect import bisect_right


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
