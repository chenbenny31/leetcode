# LC 198 House Robber (Medium) — 1D DP, take or skip
# nums[i] >= 0 is the money in house i; never rob two adjacent houses; return the max
#
# clarify:
# empty -> 0
# values >= 0 -> yes
# only the amount -> yes (which houses is a follow-up)


# core idea: best(i) = max(best(i - 1), best(i - 2) + nums[i]); only the last two matter
# T: O(n), S: O(1)
def rob(nums):
    # best total up to the previous house, and up to the one before it
    prev = 0
    prev2 = 0
    for x in nums:
        cur = max(prev, prev2 + x)
        prev2 = prev
        prev = cur
    return prev


def test(label, nums, want):
    ok = rob(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("empty", [], 0)
    test("one", [5], 5)
    test("two-take-larger", [1, 2], 2)
    test("skip-middle", [2, 1, 2], 4)
    test("take-middle", [1, 5, 1], 5)
    test("skip-two", [2, 1, 1, 2], 4)


main()

# follow-up:
# 1. houses in a circle (LC 213) -> max(rob(nums[1:]), rob(nums[:-1])) when n > 1
# 2. which houses -> keep the whole dp list, walk back from the end
# 3. binary tree (LC 337) -> each node returns (best if robbed, best if skipped)
# 4. delete and earn (LC 740) -> total per value, then rob over the values
