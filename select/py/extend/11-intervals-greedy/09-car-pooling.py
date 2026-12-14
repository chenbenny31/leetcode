# LC 1094 Car Pooling (Medium) — difference array / sweep line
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


# ==================== follow-up 1 ====================
# flight bookings (LC 1109) -> same diff, prefix sum = answer; inclusive -> last + 1


# bookings[i] = [first, last, seats], flights 1..n. T: O(n + m), S: O(n)
def corp_flight_bookings(bookings, n):
    diff = [0] * (n + 1)
    for first, last, seats in bookings:
        diff[first - 1] += seats
        diff[last] -= seats
    result = []
    cur = 0
    for i in range(n):
        cur += diff[i]
        result.append(cur)
    return result


# ==================== follow-up 3 ====================
# coords too large -> sorted (pos, delta) events, negative delta first on ties


# T: O(n log n), S: O(n)
def car_pooling_events(trips, cap):
    events = []
    for num, start, end in trips:
        events.append((start, num))
        events.append((end, -num))
    # ties on pos sort by delta, so leaving comes before boarding
    events.sort()
    on_board = 0
    for _, delta in events:
        on_board += delta
        if on_board > cap:
            return False
    return True


# ==================== follow-up 4 ====================
# max overlap of rectangles -> 2D diff at the 4 corners, then 2D prefix sums


# rects[i] = [r1, c1, r2, c2], cells inclusive. T: O(n + R * C), S: O(R * C)
def max_overlap(rects, rows, cols):
    diff = [[0] * (cols + 1) for _ in range(rows + 1)]
    for r1, c1, r2, c2 in rects:
        diff[r1][c1] += 1
        diff[r1][c2 + 1] -= 1
        diff[r2 + 1][c1] -= 1
        diff[r2 + 1][c2 + 1] += 1
    best = 0
    for r in range(rows):
        for c in range(cols):
            if r > 0:
                diff[r][c] += diff[r - 1][c]
            if c > 0:
                diff[r][c] += diff[r][c - 1]
            if r > 0 and c > 0:
                diff[r][c] -= diff[r - 1][c - 1]
            best = max(best, diff[r][c])
    return best


# ==================== follow-up 6 ====================
# my calendar III (LC 732) -> map of deltas, sweep the sorted keys after each booking


class MyCalendarThree:
    def __init__(self):
        # delta[time] = events starting - events ending at time
        self.delta = {}

    # [start, end); T: O(n log n) here, O(n) with a C++ ordered map
    def book(self, start, end):
        self.delta[start] = self.delta.get(start, 0) + 1
        self.delta[end] = self.delta.get(end, 0) - 1
        cur = 0
        best = 0
        for time in sorted(self.delta):
            cur += self.delta[time]
            best = max(best, cur)
        return best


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

# follow-up:
# 1. flight bookings (LC 1109) -> same diff, prefix sum = answer; inclusive -> last + 1
# 2. range addition (LC 370) -> diff[start] += inc, diff[end + 1] -= inc, one prefix sum
# 3. coords too large -> sorted (pos, delta) events, negative delta first on ties
# 4. max overlap of rectangles -> 2D diff at the 4 corners, then 2D prefix sums
# 5. meeting rooms II (LC 253) -> same sweep, answer = max running cnt
# 6. my calendar III (LC 732) -> map of deltas, sweep the sorted keys after each booking
# 7. range sum query 2D (LC 304) -> 2D prefix sums pre[r + 1][c + 1], 4 lookups
