# problem:
# LC 1851 Minimum Interval to Include Each Query
# Return shortest covering interval length per query in original order

# clarify:
# inclusive length -> right minus left plus one, absent -> -1

# design:
# process sorted queries with a heap by length, discarding expired tops


from heapq import heappop, heappush


# T: O((n+q)*log(n+q)), S: O(n+q)
def min_interval(intervals, queries):
    intervals = sorted(intervals)
    heap = []
    answers = {}
    i = 0
    for q in sorted(queries):
        while i < len(intervals) and intervals[i][0] <= q:
            left, right = intervals[i]
            heappush(heap, (right - left + 1, right))
            i += 1
        while heap and heap[0][1] < q:
            heappop(heap)
        answers[q] = heap[0][0] if heap else -1
    return [answers[q] for q in queries]


def test(label, intervals, queries, want):
    ok = min_interval(intervals, queries) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("nested", [[1, 5], [2, 3]], [2, 5, 6], [2, 5, -1])
    test("empty", [], [1], [-1])


main()


# follow-up:
# 1. report interval -> store original interval ID too
# 2. related problem -> intervals-greedy/must/merge-intervals.py
