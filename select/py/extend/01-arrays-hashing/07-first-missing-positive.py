# LC 41 First Missing Positive (Hard) — cyclic sort, slot as hash
# return the smallest positive int missing from unsorted nums
#
# clarify:
# bounds -> O(n) time and O(1) extra space
# may nums be modified? -> yes
# dups / zeros / negatives -> possible
# empty nums -> 1


# core idea: the answer is in 1..n+1, so put each value v in 1..n at slot v - 1, then
# find the first slot that misfits
# T: O(n), S: O(1)
def first_missing_positive(nums):
    n = len(nums)
    for i in range(n):
        # each swap puts one value home for good: at most n swaps in total;
        # the home-slot check also stops a duplicate from swapping forever
        while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
            # read the home slot first: nums[i] changes during the swap
            home = nums[i] - 1
            nums[i], nums[home] = nums[home], nums[i]
    for i in range(n):
        if nums[i] != i + 1:
            return i + 1
    return n + 1


# ==================== follow-up 2 ====================
# mark by sign -> non-positives become n + 1, value v present = nums[v - 1] negative

# T: O(n), S: O(1)
def first_missing_positive_sign(nums):
    n = len(nums)
    for i in range(n):
        if nums[i] <= 0:
            nums[i] = n + 1
    for i in range(n):
        val = abs(nums[i])
        if val <= n and nums[val - 1] > 0:
            nums[val - 1] = -nums[val - 1]
    for i in range(n):
        # still positive: value i + 1 never appeared
        if nums[i] > 0:
            return i + 1
    return n + 1


# ==================== follow-up 3 ====================
# all missing in 1..n (LC 448, values in 1..n) -> same sign marks, report slots > 0

# T: O(n), S: O(1) besides the output
def find_disappeared(nums):
    n = len(nums)
    for i in range(n):
        slot = abs(nums[i]) - 1
        if nums[slot] > 0:
            nums[slot] = -nums[slot]
    missing = []
    for i in range(n):
        if nums[i] > 0:
            missing.append(i + 1)
    return missing


# ==================== tests ====================


def test(label, nums, want):
    ok = first_missing_positive(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("gap", [2, -5, 1, 4], 3)
    test("all-present", [3, 1, 2], 4)
    test("too-big", [5, 6], 1)
    test("dups", [1, 1], 2)


main()

# follow-up:
# 1. why not a hash set -> O(n) space; the array itself is the n-slot set
# 2. mark by sign -> non-positives become n + 1, value v present = nums[v - 1] negative
# 3. all missing in 1..n (LC 448, values in 1..n) -> same sign marks, report slots > 0
