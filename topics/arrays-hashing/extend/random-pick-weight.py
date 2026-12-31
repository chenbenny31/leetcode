# problem:
# LC 528 Random Pick with Weight (Medium)
# pickIndex() returns i with probability w[i] / sum(w)

# clarify:
# weights -> assumed positive ints
# empty w -> assumed non-empty

# design:
# prefix sums + binary search
# prefix sums of weights, upper_bound of a random point


import random


# weights are positive ints
# T: O(n) build, O(log n) pick, S: O(n)
class WeightedPicker:
    def __init__(self, weights):
        # prefix[i] = sum of weights[0..i]
        self.prefix = []
        total = 0
        for weight in weights:
            total += weight
            self.prefix.append(total)

    def pickIndex(self):
        point = random.randint(0, self.prefix[-1] - 1)
        # first position whose prefix sum is > point
        lo = 0
        hi = len(self.prefix)
        while lo < hi:
            mid = (lo + hi) // 2
            if self.prefix[mid] <= point:
                lo = mid + 1
            else:
                hi = mid
        return lo


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    test("single", WeightedPicker([3]).pickIndex(), 0)
    test("range", WeightedPicker([1, 4]).pickIndex() in (0, 1), True)


main()


# follow-up:
# 1. changing weights -> maintain a Fenwick tree of prefix sums
# 2. related problem -> design/must/shuffle-an-array.py
