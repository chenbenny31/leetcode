# 18 · Meeting Rooms III (LC 2402, Hard) — two heaps
# Process meetings in start order. Return the room with the most bookings.
#
# clarify:
# meetings -> [start, end), unique starts
# all busy -> delay until the earliest room frees up, preserve duration
# ties -> lowest room id for both assignment and result

import heapq


# T: O(n + m log(n + m)), S: O(n + m)  # n rooms, m meetings
# core idea: use the lowest idle id or take the earliest (finish, id) pair.
def most_booked(n, meetings):
    free = list(range(n))
    heapq.heapify(free)
    busy = []  # (finish, room)
    count = [0] * n
    for start, end in sorted(meetings):
        dur = end - start

        # Release every room available at the requested start.
        while busy and busy[0][0] <= start:
            _, room = heapq.heappop(busy)
            heapq.heappush(free, room)

        # Preserve the duration if the meeting has to wait.
        if free:
            ready = start
            room = heapq.heappop(free)
        else:
            ready, room = heapq.heappop(busy)
        heapq.heappush(busy, (ready + dur, room))
        count[room] += 1

    return most_used(count)


def most_used(count):
    best = 0
    for room in range(1, len(count)):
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


def earliest_room(free, busy, start):
    while busy and busy[0][0] <= start:
        _, room = heapq.heappop(busy)
        heapq.heappush(free, room)
    if free:
        return start, free[0]
    return busy[0]


# T: O(n + m log(n + m) + mc), S: O(n + m)  # c distinct room sizes
# core idea: compare the earliest available room in each eligible size class.
def most_booked_by_size(sizes, meetings):
    free = {}
    busy = {}
    for room in range(len(sizes)):
        size = sizes[room]
        if size not in free:
            free[size] = []
            busy[size] = []
        free[size].append(room)
    # Initial idle lists are already heaps because ids were appended in order.
    count = [0] * len(sizes)
    for start, end, need in sorted(meetings):
        dur = end - start
        best = None
        for size in free:
            if size < need:
                continue
            ready, room = earliest_room(free[size], busy[size], start)
            candidate = (ready, size, room)
            if best is None or candidate < best:
                best = candidate

        if best is None:
            raise ValueError("no room large enough")

        # Remove the chosen room from the heap that supplied it.
        ready, size, room = best
        if ready == start:
            heapq.heappop(free[size])
        else:
            heapq.heappop(busy[size])
        heapq.heappush(busy[size], (ready + dur, room))
        count[room] += 1

    return most_used(count)
