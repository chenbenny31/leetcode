# problem:
# LC 1942 The Number of the Smallest Unoccupied Chair
# Assign the lowest free chair at each arrival and return the target chair

# clarify:
# departures -> free their chairs before arrivals at that time

# design:
# release expired occupied chairs into a min-heap of free IDs


from heapq import heappop, heappush


# T: O(n*log(n)), S: O(n)
def smallest_chair(times, target):
    free = list(range(len(times)))
    busy = []
    for i in sorted(range(len(times)), key=lambda j: times[j][0]):
        start, end = times[i]
        while busy and busy[0][0] <= start:
            time, chair = heappop(busy)
            heappush(free, chair)
        chair = heappop(free)
        if i == target:
            return chair
        heappush(busy, (end, chair))


def test(label, times, target, want):
    ok = smallest_chair(times, target) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("reuse", [[1, 4], [2, 5], [4, 6]], 2, 0)
    test("occupied", [[1, 4], [2, 5]], 1, 1)


main()


# follow-up:
# 1. return seating plan -> record assignment by friend ID
# 2. related problem -> intervals-greedy/must/meeting-rooms-ii.py
