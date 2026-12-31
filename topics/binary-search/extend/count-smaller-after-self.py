# problem:
# LC 315 Count of Smaller Numbers After Self (Hard)
# for each i, count the j > i with nums[j] < nums[i]

# clarify:
# value range -> [-1e4, 1e4] (given); the tree is sized for exactly that
# equal values -> not counted (strictly smaller only)
# empty input -> []

# design:
# Fenwick tree
# BIT over value ranks; scan from right, query, add


class NumArray:
    def __init__(self, nums):
        # cur values, to turn an assignment into a delta
        self.nums = [0] * len(nums)
        # 1-indexed; tree[i] = sum of the (i & -i) values ending at pos i
        self.tree = [0] * (len(nums) + 1)
        for i in range(len(nums)):
            self.update(i, nums[i])

    # sum of the first cnt values
    def prefix(self, cnt):
        total = 0
        i = cnt
        while i > 0:
            total += self.tree[i]
            i -= i & -i
        return total

    def update(self, index, val):
        delta = val - self.nums[index]
        self.nums[index] = val
        # every node whose range contains pos index + 1
        i = index + 1
        while i < len(self.tree):
            self.tree[i] += delta
            i += i & -i

    def sumRange(self, left, right):
        return self.prefix(right + 1) - self.prefix(left)


# T: O(n log n), S: O(n)
def count_smaller(nums):
    # rank[val] = 1-based position among the distinct values
    rank = {}
    for val in sorted(nums):
        if val not in rank:
            rank[val] = len(rank) + 1
    # counts of the ranks seen so far, on the right of the cur position
    seen = NumArray([0] * len(rank))
    res = [0] * len(nums)
    for i in range(len(nums) - 1, -1, -1):
        pos = rank[nums[i]] - 1
        res[i] = seen.prefix(pos)
        seen.update(pos, seen.nums[pos] + 1)
    return res


def test(label, nums, want):
    got = count_smaller(nums)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("mixed", [4, 1, 3, 2], [3, 0, 1, 0])
    test("duplicates", [2, 2, 2], [0, 0, 0])
    test("negatives-extremes", [10000, -10000, 0], [2, 0, 0])
    test("single", [7], [0])


main()


# follow-up:
# 1. count greater -> subtract prefix frequency from total seen
# 2. related problem -> design/must/range-sum-query-mutable.py
