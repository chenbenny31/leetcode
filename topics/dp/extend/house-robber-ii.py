# problem:
# LC 213 House Robber II (Medium)
# House Robber with the houses in a circle (first and last are adjacent); return the
# maximum cash

# clarify:
# one house -> its value
# empty nums -> 0
# first and last house -> adjacent, never both

# design:
# two linear runs
# skip either the first or the last house


# LC 213: the first and last houses touch, so one of them is left out
# T: O(n), S: O(1)
def rob_circle(nums):
    if len(nums) == 1:
        return nums[0]

    def rob_range(start, end):
        prev = 0
        prev2 = 0
        for i in range(start, end):
            cur = max(prev, prev2 + nums[i])
            prev2 = prev
            prev = cur
        return prev

    n = len(nums)
    return max(rob_range(0, n - 1), rob_range(1, n))


def test(label, nums, want):
    got = rob_circle(nums)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("wrap-adjacent", [4, 1, 1, 4], 5)
    test("three", [2, 3, 2], 3)
    test("single", [5], 5)


main()


# follow-up:
# 1. tree input -> compute take and skip for each subtree
# 2. related problem -> dp/must/house-robber.py
