# problem:
# LC 2402 Meeting Rooms III (Hard)
# each meeting takes the lowest free room, or waits for the room that frees first;
# return the room that held the most meetings

# clarify:
# room freed at time t -> can take a meeting that starts at t
# delayed meeting -> keeps its duration
# rooms tie on end time or on count -> lowest room num
# meetings unsorted -> sorted by start here (starts are distinct)

# design:
# two heaps: free and busy rooms
# heap of free room ids + heap of (end, room)


import heapq


# LC 2402 Meeting Rooms III: rooms 0..n-1, distinct starts. A meeting takes the free
# room with the smallest id; if none is free it waits for the room that frees first
# (smallest id on a tie) and keeps its duration. Return the room used most, smallest
# id on a tie
# T: O(m log m + m log n), S: O(n)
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


def test(label, n, meetings, want):
    got = most_booked(n, meetings)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("reuse-free", 2, [[0, 10], [1, 2], [3, 4]], 1)
    test("delay-earliest-end", 2, [[0, 10], [1, 3], [2, 4]], 1)
    test("delay-tie", 2, [[0, 10], [1, 5], [2, 7], [3, 4]], 0)


main()


# follow-up:
# 1. return schedule -> record room and actual start on assignment
# 2. related problem -> intervals-greedy/must/meeting-rooms-ii.py
