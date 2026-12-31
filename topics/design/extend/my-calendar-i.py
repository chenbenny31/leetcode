# problem:
# LC 729 My Calendar I (Medium)
# book(startTime, endTime) adds the half-open event [startTime, endTime) and returns
# true only if it overlaps no booked event

# clarify:
# touching events [10, 20) and [20, 30) -> no overlap
# rejected booking -> calendar unchanged
# empty event (start = end) -> not expected (LC: start < end)

# design:
# sorted events
# binary search by start, then check the previous and next events


# T: O(n) per accepted insertion, O(log n) per rejection, S: O(n)
class MyCalendar:
    def __init__(self):
        self.events = []

    def book(self, start, end):
        lo = 0
        hi = len(self.events)
        while lo < hi:
            mid = (lo + hi) // 2
            if self.events[mid][0] < start:
                lo = mid + 1
            else:
                hi = mid
        if lo and self.events[lo - 1][1] > start:
            return False
        if lo < len(self.events) and self.events[lo][0] < end:
            return False
        self.events.insert(lo, (start, end))
        return True


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    cal = MyCalendar()
    test("first", cal.book(2, 5), True)
    test("overlap", cal.book(3, 6), False)
    test("touching", cal.book(5, 7), True)
    test("left-overlap", cal.book(1, 3), False)
    test("before", cal.book(0, 2), True)


main()


# follow-up:
# 1. allow double booking -> track pairwise intersections
# 2. peak concurrency -> sweep endpoint deltas
