# 13 · Num of Intervals Covering Each Query Time (Cloudflare phone screen, 2024-05)
# "like meeting rooms": given intervals and a list of query times, return for each
# query how many intervals contain it; times go up to 1e9. The candidate wrote brute
# force, then was asked for something faster (statement reconstructed from a two-line
# post; the replies suggest sorting with a sweep line or a heap)
#
# clarify:
# ends -> ask; assumed half-open [start, end), as in meeting rooms
# queries -> any order, repeats allowed; answers in the order given
# times up to 1e9 -> no array over the time axis

# first position in sorted arr whose value is > t, in [0, len(arr)]
def upper_bound(arr, t):
    lo = 0
    hi = len(arr)
    while lo < hi:
        mid = (lo + hi) // 2
        if arr[mid] <= t:
            lo = mid + 1
        else:
            hi = mid
    return lo


# step 1, what the candidate wrote first: check every interval for every query
# T: O(n * q), S: O(q)
def cover_counts_brute(intervals, queries):
    res = []
    for t in queries:
        cnt = 0
        for start, end in intervals:
            if start <= t < end:
                cnt += 1
        res.append(cnt)
    return res


# core idea: covering t = started at or before t, minus ended at or before t; each is
# one binary search in a sorted list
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
        began = upper_bound(starts, t)
        ended = upper_bound(ends, t)
        res.append(began - ended)
    return res


def test(label, intervals, queries, want):
    ok = cover_counts(intervals, queries) == want
    ok = ok and cover_counts_brute(intervals, queries) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("two-overlapping", [[1, 5], [3, 8]], [0, 1, 3, 5, 8], [0, 1, 2, 1, 0])
    test("start-is-in", [[1, 10]], [1], [1])
    test("end-is-out", [[1, 10]], [10], [0])
    test("same-interval-twice", [[2, 4], [2, 4]], [3], [2])
    test("nested", [[1, 10], [2, 3], [4, 6]], [2, 5, 9], [2, 2, 1])
    test("queries-unsorted-repeated", [[1, 5]], [7, 2, 2], [0, 1, 1])
    test("no-intervals", [], [5], [0])
    test("large-times", [[0, 1000000000]], [999999999], [1])


main()
