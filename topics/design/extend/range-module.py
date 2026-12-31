# problem:
# LC 715 Range Module (Hard)
# add, remove, and query tracked half-open ranges [left, right)

# clarify:
# range shape -> half-open, left < right (LC)
# touching ranges [10, 20) and [20, 30) -> merged into one
# remove from the middle -> splits a range in two
# query across a gap -> false

# design:
# disjoint ranges
# keep sorted half-open ranges, merge on add and split on removal


# T: O(n) per update, O(log n) per query, S: O(n)
class RangeModule:
    def __init__(self):
        self.ranges = []

    def addRange(self, left, right):
        res = []
        for a, b in self.ranges:
            if b < left:
                res.append((a, b))
            elif right < a:
                res.append((left, right))
                left, right = a, b
            else:
                left = min(left, a)
                right = max(right, b)
        res.append((left, right))
        self.ranges = res

    def removeRange(self, left, right):
        res = []
        for a, b in self.ranges:
            if a < left:
                res.append((a, min(b, left)))
            if b > right:
                res.append((max(a, right), b))
        self.ranges = res

    def queryRange(self, left, right):
        lo = 0
        hi = len(self.ranges)
        while lo < hi:
            mid = (lo + hi) // 2
            if self.ranges[mid][0] <= left:
                lo = mid + 1
            else:
                hi = mid
        return lo > 0 and self.ranges[lo - 1][1] >= right


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    ranges = RangeModule()
    ranges.addRange(2, 10)
    ranges.removeRange(4, 7)
    test("gap", ranges.queryRange(3, 8), False)
    test("left", ranges.queryRange(2, 4), True)
    ranges.addRange(4, 7)
    test("restored", ranges.queryRange(2, 10), True)
    ranges.addRange(12, 14)
    ranges.addRange(0, 1)
    test("partial", ranges.queryRange(1, 3), False)
    test("separate", ranges.queryRange(12, 14), True)


main()


# follow-up:
# 1. many updates -> lazy dynamic segment tree
# 2. total coverage -> sum end minus start across disjoint ranges
