# problem:
# LC 1353 Maximum Number of Events That Can Be Attended (Medium)
# attend at most one event a day, on any day of its inclusive [start, end]; return the
# maximum events attended

# clarify:
# end day -> inclusive
# same interval listed twice -> two events
# empty events -> 0
# gaps between events -> empty days are jumped over
# input -> sorting a copy

# design:
# each day attend the started event that ends first (min-heap of ends)


from heapq import heappop, heappush


# T: O(n log n), S: O(n)
def max_events(events):
    events = sorted(events)
    day = 0
    count = 0
    i = 0
    heap = []
    while heap or i < len(events):
        if not heap:
            day = max(day, events[i][0])
        while i < len(events) and events[i][0] <= day:
            heappush(heap, events[i][1])
            i += 1
        while heap and heap[0] < day:
            heappop(heap)
        if heap:
            heappop(heap)
            count += 1
        day += 1
    return count


def test(label, events, want):
    got = max_events(events)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("chain", [[1, 2], [2, 3], [3, 4]], 3)
    test("same-day", [[1, 1], [1, 1]], 1)
    test("squeeze", [[1, 3], [1, 3], [1, 3], [3, 3]], 3)
    test("gap", [[1, 2], [5, 6]], 2)


main()


# follow-up:
# 1. k events per day -> pop up to k deadlines
# 2. whole events -> weighted interval scheduling
