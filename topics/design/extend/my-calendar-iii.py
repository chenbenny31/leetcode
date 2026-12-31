# problem:
# LC 732 My Calendar III
# Return the peak overlap after each booking

# clarify:
# ranges -> half-open

# design:
# map of deltas, sweep the sorted keys after each booking


# T: O(n*log(n)), S: O(n)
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


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    c = MyCalendarThree()
    test("first", c.book(1, 3), 1)
    test("overlap", c.book(2, 4), 2)


main()


# follow-up:
# 1. many bookings -> lazy segment tree storing peak count
# 2. related problem -> intervals-greedy/must/car-pooling.py
