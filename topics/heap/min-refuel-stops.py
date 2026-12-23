# problem:
# LC 871 Minimum Number of Refueling Stops (Hard)
# a car with startFuel (1 fuel per mile) refuels at stations {position, fuel}; return
# the fewest stops needed to reach target

# clarify:
# startFuel >= target -> 0 stops
# target not reachable -> return -1
# arriving at a station with 0 fuel -> it can still be used
# station order -> assumed ascending by position

# design:
# greedy + max-heap
# when stuck, refuel after the fact at the biggest station already passed


from heapq import heappop, heappush


# T: O(n log n), S: O(n)
def min_refuel_stops(target, fuel, stations):
    heap = []
    i = 0
    stops = 0
    while fuel < target:
        while i < len(stations) and stations[i][0] <= fuel:
            heappush(heap, -stations[i][1])
            i += 1
        if not heap:
            return -1
        fuel -= heappop(heap)
        stops += 1
    return stops


def test(label, target, fuel, stations, want):
    got = min_refuel_stops(target, fuel, stations)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("two-stops", 50, 10, [[5, 20], [10, 15], [30, 40]], 2)
    test("no-stop", 10, 10, [], 0)
    test("unreachable", 100, 10, [[20, 100]], -1)


main()


# follow-up:
# 1. chosen stops -> keep station indices in the heap
# 2. alternative DP -> farthest reachable distance per stop count
