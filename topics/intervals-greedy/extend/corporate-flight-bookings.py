# problem:
# LC 1109 Corporate Flight Bookings
# Sum reserved seats for each flight across inclusive ranges

# clarify:
# flight IDs -> one-based

# design:
# add deltas at the first flight and past the last, then take prefix sums


# bookings[i] = [first, last, seats], flights 1..n
# T: O(n+m), S: O(n)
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


def test(label, bookings, n, want):
    ok = corp_flight_bookings(bookings, n) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("overlap", [[1, 2, 3], [2, 2, 1]], 2, [3, 4])
    test("single", [[1, 1, 3]], 2, [3, 0])


main()


# follow-up:
# 1. online queries -> Fenwick tree of endpoint deltas
# 2. related problem -> intervals-greedy/must/car-pooling.py
