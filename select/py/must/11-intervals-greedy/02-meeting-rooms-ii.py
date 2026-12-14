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


# ==================== follow-up 1 ====================
# sweep -> +1 at each start, -1 at each end; sort (time, delta); max running sum

# rooms in use = running sum of +1 at a start and -1 at an end; at equal times -1
# sorts first, so a room freed at t is free for a meeting at t. T: O(n log n)
def min_meeting_rooms_sweep(intervals):
    events = []
    for start, end in intervals:
        events.append((start, 1))
        events.append((end, -1))
    events.sort()
    cur = 0
    best = 0
    for _, delta in events:
        cur += delta
        best = max(best, cur)
    return best


# ==================== follow-up 3 ====================
# which room each meeting gets (LC 2402) -> heap of free room ids + heap of (end, room)

# LC 2402 Meeting Rooms III: rooms 0..n-1, distinct starts. A meeting takes the free
# room with the smallest id; if none is free it waits for the room that frees first
# (smallest id on a tie) and keeps its duration. Return the room used most, smallest
# id on a tie. T: O(m log m + m log n), S: O(n)
def most_booked(n, meetings):
    # free room ids, smallest on top
    free = list(range(n))
    # (end time, room id) of the rooms in use, earliest end on top
    busy = []
    count = [0] * n
    for start, end in sorted(meetings):
        # every room that is done by start becomes free
        while busy and busy[0][0] <= start:
            room = heapq.heappop(busy)[1]
            heapq.heappush(free, room)
        if free:
            room = heapq.heappop(free)
            heapq.heappush(busy, (end, room))
        else:
            # wait for the first room to free up; the meeting moves by the wait
            free_at, room = heapq.heappop(busy)
            heapq.heappush(busy, (free_at + end - start, room))
        count[room] += 1
    # strict >, so a tie keeps the smaller id
    best = 0
    for room in range(1, n):
        if count[room] > count[best]:
            best = room
    return best


# ==================== tests ====================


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
# 4. closed ends (LC 2406) -> free a room only when end < start
# 5. car pooling (LC 1094) -> difference array of passengers over the stops
