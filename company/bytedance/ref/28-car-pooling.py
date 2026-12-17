# 28 · Car Pooling (LC 1094, Medium) — Sweep line
# Adapted from select/py/extend/11-intervals-greedy/09-car-pooling.py
# trips[i] = [passengers, from, to]; stops 0..1000, the car only drives forward
# return if the load never exceeds capacity
#
# clarify:
# stop range -> 0..1000, array fits; larger -> sorted events
# leave at `to` before others board -> subtract at `to` itself
# trips unsorted -> ok, diff array needs no order

from collections import defaultdict

MAX_STOP = 1000


# T: O(n), S: O(1)  # fixed stops 0..1000
# core idea: each trip adds passengers at its start and removes them at its end.
def car_pooling(trips, capacity):
    # 1. Combine pickups and drop-offs at each stop.
    diff = [0] * (MAX_STOP + 1)
    for count, start, end in trips:
        diff[start] += count
        diff[end] -= count

    # 2. Check the load after everyone at this stop has boarded or left.
    load = 0
    for change in diff:
        load += change
        if load > capacity:
            return False
    return True


# ==================== tests ====================


def test(label, trips, cap, want):
    ok = car_pooling(trips, cap) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("overlap-over-capacity", [[2, 1, 5], [3, 3, 7]], 4, False)
    test("overlap-fits", [[2, 1, 5], [3, 3, 7]], 5, True)
    test("leave-then-board-same-stop", [[2, 1, 5], [3, 5, 7]], 3, True)
    test("last-stop", [[4, 0, 1000]], 4, True)


main()


# ==================== follow-up 1 ====================
# Stops can be as large as 10^12.


# T: O(n log n), S: O(n)
# core idea: combine pickups and drop-offs at the same stop before checking capacity.
def car_pooling_sparse(trips, capacity):
    # 1. Store only stops where passengers enter or leave.
    diff = defaultdict(int)
    for count, start, end in trips:
        diff[start] += count
        diff[end] -= count

    # 2. Visit those stops in travel order.
    load = 0
    for stop in sorted(diff):
        load += diff[stop]
        if load > capacity:
            return False
    return True
