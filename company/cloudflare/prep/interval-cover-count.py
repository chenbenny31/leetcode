"""
clarify:
    ends -> assum [start, end)
    queries in any order allow dup
    time up to 1e9 -> no array
"""

def upper_bound(arr, target):
    lo = 0
    hi = len(arr)
    while lo < hi:
        mid = (lo + hi) // 2
        if arr[mid] <= target:
            lo = mid + 1
        else:
            hi = mid
    return lo

# T: O(n * q), S: O(q)
def cover_counts_brute(intervals, queries):
    res = []
    for q in queries:
        count = 0
        for start, end in intervals:
            if start <= q < end:
                count += 1
        res.append(count)
    return res

# cover t = start at or before t, minus end at or before t, each is binary search
# T: O((nlog n + qlog n), S: O(n)
def cover_counts(intervals, queries):
    starts = []
    ends = []
    for start, end in intervals:
        starts.append(start)
        ends.append(end)
    starts.sort()
    ends.sort()

    res = []
    # running(q) = (+1 at/before q) + (-1 at/before q) = #(start <= q) - #(end <= q)
    for q in queries:
        begin = upper_bound(starts, q)
        close = upper_bound(ends, q)
        res.append(begin - close)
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
