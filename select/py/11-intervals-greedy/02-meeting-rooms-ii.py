# LC 253 Meeting Rooms II (Medium) — sort by start + min-heap of end times
# meetings [start, end), half-open; return the min num of rooms so that no two meetings
# in one room overlap
#
# clarify:
# end == next start -> the room is free again
# empty -> 0

import heapq


# core idea: in start order, reuse the room that frees up first if it is free by now;
# the heap holds the end time of every room in use
# T: O(n log n), S: O(n)
def min_meeting_rooms(intervals):
    # end times of the rooms in use; the earliest on top
    ends = []
    for start, end in sorted(intervals):
        if ends and ends[0] <= start:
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

# follow-up:
# 1. sweep -> +1 at each start, -1 at each end; sort (time, delta); max running sum
# 2. can one person attend all (LC 252) -> sort, each start >= the previous end
# 3. which room each meeting gets (LC 2402) -> heap of free room ids + heap of (end, room)
