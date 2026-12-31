# problem:
# LC 303 Range Sum Query - Immutable (Easy)
# sumRange(left, right): sum of nums[left..right], both ends included; nums never changes

# clarify:
# many queries? -> yes, so precompute once
# 0 <= left <= right < n -> yes, no bounds checks

# design:
# plain prefix sums, O(1) per query


# T: O(n) build, O(1) per query, S: O(n)
class ImmutableNumArray:
    def __init__(self, nums):
        # prefix[i] = sum of the first i values
        self.prefix = [0]
        for val in nums:
            self.prefix.append(self.prefix[-1] + val)

    def sumRange(self, left, right):
        return self.prefix[right + 1] - self.prefix[left]


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    a = ImmutableNumArray([3, -1, 2])
    test("suffix", a.sumRange(1, 2), 1)
    test("first", a.sumRange(0, 0), 3)


main()


# follow-up:
# 1. point updates -> use a Fenwick tree
# 2. related problem -> design/must/range-sum-query-mutable.py
