"""
meetings [start, end), return the min of rooms to hold all meetings

clarify:
    end==nxt-start, room is freed again
    empty meetings -> 0
"""

import heapq

# sorted in start order, re-use the room when free by now, hold holds the end time of room in use
# T: O(nlogn), S: O(n)
def min_meeting_rooms(intervals):
    ends = []  # min-heap, top by min end-time
    for start, end in sorted(intervals):
        if ends and ends[0] <= start:  # re-use the earlist-ending room
            heapq.heappop(ends)
        heapq.heappush(ends, end)
    return len(ends)

def test(label, intervals, want):
    ok = min_meeting_rooms(intervals) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("empty", [], 0)
    test("one", [[1, 2]], 1)
    test("back-to-back", [[1, 2], [2, 3]], 1)
    test("overlap", [[1, 3], [2, 4]], 2)
    test("unsorted", [[2, 4], [1, 3]], 2)
    test("nested", [[1, 10], [2, 3], [4, 5]], 2)
    test("three-at-once", [[1, 4], [2, 5], [3, 6]], 3)


main()
