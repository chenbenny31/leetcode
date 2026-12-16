# 28 · Car Pooling (LC 1094, Medium) — Sweep line
# Adapted from select/py/extend/11-intervals-greedy/09-car-pooling.py
# trips[i] = [passengers, from, to]; stops 0..1000, the car only drives forward
# return if the load never exceeds capacity
#
# clarify:
# stop range -> 0..1000, array fits; larger -> sorted events
# leave at `to` before others board -> subtract at `to` itself
# trips unsorted -> ok, diff array needs no order
# num of trips -> O(n + stops) either way

MAX_STOP = 1000


# core idea: diff[from] += p, diff[to] -= p; running sum = load, must stay <= capacity
# T: O(n + stops), S: O(stops)
def car_pooling(trips, capacity):
    # diff[stop] = boarding - leaving at that stop
    diff = [0] * (MAX_STOP + 1)
    for trip in trips:
        diff[trip[1]] += trip[0]
        # subtract at `to` itself: seats already free there
        diff[trip[2]] -= trip[0]
    on_board = 0
    for change in diff:
        on_board += change
        if on_board > capacity:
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


# core idea: combine pickups and drop-offs at the same stop before checking capacity.
# T: O(n log(n + 1)), S: O(n)
def car_pooling_sparse(trips, capacity):
    delta = {}
    for passengers, start, end in trips:
        delta[start] = delta.get(start, 0) + passengers
        delta[end] = delta.get(end, 0) - passengers
    load = 0
    for stop in sorted(delta):
        load += delta[stop]
        if load > capacity:
            return False
    return True
