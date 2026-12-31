# problem:
# LC 2276 Count Integers in Intervals (Hard)
# add(left, right) adds [left, right] to a set; count() returns the set's size

# clarify:
# range ends -> both inclusive; left <= right assumed (given)
# overlapping adds -> each int is counted once
# adjacent ranges [1,2], [3,4] -> stay two entries; the count is still right
# count() before any add -> 0

# design:
# dynamic segment tree
# cover an implicit segment tree, skip nodes already fully covered


# T: O(log U) per add and O(1) per count, S: O(q log U) after q adds
class CountIntervals:
    def __init__(self):
        self.covered = {}

    def add(self, left, right):

        def update(node, lo, hi):
            if hi < left or right < lo:
                return
            if self.covered.get(node, 0) == hi - lo + 1:
                return
            if left <= lo and hi <= right:
                self.covered[node] = hi - lo + 1
                return
            mid = (lo + hi) // 2
            child = 2 * node
            update(child, lo, mid)
            update(child + 1, mid + 1, hi)
            count = self.covered.get(child, 0)
            self.covered[node] = count + self.covered.get(child + 1, 0)
        update(1, 1, 10**9)

    def count(self):
        return self.covered.get(1, 0)


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    ranges = CountIntervals()
    ranges.add(2, 4)
    ranges.add(6, 7)
    test("disjoint", ranges.count(), 5)
    ranges.add(4, 6)
    test("merged", ranges.count(), 6)


main()


# follow-up:
# 1. removal -> split partially covered ranges
# 2. kth covered point -> descend using covered counts in the left subtree
