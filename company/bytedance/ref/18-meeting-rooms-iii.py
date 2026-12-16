# 18 · Meeting Rooms III (LC 2402; recommended for ByteDance infra, not a reported
# question). n rooms 0..n-1; meetings [start, end) with unique starts. Take meetings by
# start time; each goes to the lowest-numbered free room. If none is free, it waits
# for the room that frees up first (lowest number on ties) and keeps its length.
# Return the room that held the most meetings, lowest number on ties.
# core idea: a heap of free room numbers + a heap of (end time, room) for busy rooms.

import heapq


# T: O(m log m + m log n), S: O(n).
def most_booked(n, meetings):
    free = list(range(n))
    heapq.heapify(free)
    # busy = (time the room frees up, room)
    busy = []
    count = [0] * n
    for start, end in sorted(meetings):
        while len(busy) > 0 and busy[0][0] <= start:
            room = heapq.heappop(busy)[1]
            heapq.heappush(free, room)
        if len(free) > 0:
            room = heapq.heappop(free)
            heapq.heappush(busy, (end, room))
        else:
            # delayed: it starts when the first room frees up, same duration
            ready, room = heapq.heappop(busy)
            heapq.heappush(busy, (ready + end - start, room))
        count[room] += 1

    best = 0
    for room in range(n):
        if count[room] > count[best]:
            best = room
    return best


def test(label, n, meetings, want):
    print(label, "PASS" if most_booked(n, meetings) == want else "FAIL")


def main():
    test("lc-example-1", 2, [[0, 10], [1, 5], [2, 7], [3, 4]], 0)
    test("lc-example-2", 3, [[1, 20], [2, 10], [3, 5], [4, 9], [6, 8]], 1)


main()


# ==================== follow-up 1 ====================
# Meetings are (start, end, attendees) with unique starts. Book in arrival order.
# Choose earliest feasible start, then smallest suitable room size, then id.
# A later small meeting can start before an already delayed large meeting.


# core idea: keep separate idle and busy heaps per size class. Assume few classes.
# T: O(n + m log(m + 1) + m * (classes + log(n + 1))), S: O(n + m)
def most_booked_by_size(sizes, meetings):
    free = {}
    busy = {}
    for room, size in enumerate(sizes):
        free.setdefault(size, []).append(room)
        busy.setdefault(size, [])
    # Initial idle lists are already heaps because ids were appended in order.
    count = [0] * len(sizes)
    for start, end, need in sorted(meetings):
        best = None
        for size in free:
            if size < need:
                continue
            idle = free[size]
            used = busy[size]
            while used and used[0][0] <= start:
                _, room = heapq.heappop(used)
                heapq.heappush(idle, room)
            if idle:
                candidate = (start, size, idle[0])
            else:
                ready, room = used[0]
                candidate = (ready, size, room)
            if best is None or candidate < best:
                best = candidate

        if best is None:
            raise ValueError("no room large enough")
        ready, size, room = best
        if ready == start:
            heapq.heappop(free[size])
        else:
            heapq.heappop(busy[size])
        heapq.heappush(busy[size], (ready + end - start, room))
        count[room] += 1

    winner = 0
    for room in range(len(count)):
        if count[room] > count[winner]:
            winner = room
    return winner
