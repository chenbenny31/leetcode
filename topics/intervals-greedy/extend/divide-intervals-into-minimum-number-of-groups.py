# problem:
# LC 2406 Divide Intervals Into Minimum Number of Groups
# Minimize groups of disjoint closed intervals

# clarify:
# touching endpoints -> overlap

# design:
# reuse a group only when its end is strictly before the next start


from heapq import heappop, heappush


# T: O(n*log(n)), S: O(n)
def min_groups(intervals):
    heap = []
    for left, right in sorted(intervals):
        if heap and heap[0] < left:
            heappop(heap)
        heappush(heap, right)
    return len(heap)


def test(label, intervals, want):
    ok = min_groups(intervals) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("touching", [[1, 2], [2, 3]], 2)
    test("separate", [[1, 2], [3, 4]], 1)


main()


# follow-up:
# 1. group IDs -> store an ID with every end time
# 2. related problem -> intervals-greedy/must/meeting-rooms-ii.py
