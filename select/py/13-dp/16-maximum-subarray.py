# LC 53 Maximum Subarray (Medium) — Kadane
# return the largest sum of a non-empty contiguous subarray
#
# clarify:
# all negative -> the largest single value (the subarray is non-empty)
# len >= 1 -> yes


# core idea: the best sum ending at i is either nums[i] alone or the best ending at
# i - 1 plus nums[i]
# T: O(n), S: O(1)
def max_sub_array(nums):
    cur = nums[0]
    best = nums[0]
    for i in range(1, len(nums)):
        cur = max(nums[i], cur + nums[i])
        best = max(best, cur)
    return best


def test(label, nums, want):
    ok = max_sub_array(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("one", [5], 5)
    test("all-negative", [-3, -1, -2], -1)
    test("all-positive", [1, 2], 3)
    test("dip-kept", [3, -1, 3], 5)
    test("restart", [1, -5, 2], 2)


main()

# follow-up:
# 1. return the subarray -> note the start whenever cur restarts at nums[i]
# 2. circular (LC 918) -> max(best, total - min subarray), unless all are negative
# 3. max product (LC 152) -> track both max and min ending here
