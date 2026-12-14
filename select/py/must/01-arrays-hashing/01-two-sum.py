# LC 1 Two Sum (Easy) — dict of earlier values
# return the idxs [i, j] (i < j) of the two nums that add up to target
#
# clarify:
# exactly one answer -> LC guarantees it; return [] if none (assumption)
# the same element twice -> no (i != j); two equal values at different idxs are fine
# negatives -> allowed


# core idea: for each num, look up target - num among the nums already seen
# T: O(n), S: O(n)
def two_sum(nums, target):
    # seen[value] = idx where value was seen
    seen = {}
    for i in range(len(nums)):
        need = target - nums[i]
        if need in seen:
            return [seen[need], i]
        seen[nums[i]] = i
    return []


# ==================== follow-up 1 ====================
# sorted input -> two pointers from both ends, O(1) space

# LC 167: nums sorted ascending; a small sum moves lo up, a big one moves hi down
# T: O(n), S: O(1)
def two_sum_sorted(nums, target):
    lo = 0
    hi = len(nums) - 1
    while lo < hi:
        total = nums[lo] + nums[hi]
        if total == target:
            return [lo, hi]
        if total < target:
            lo += 1
        else:
            hi -= 1
    return []


# ==================== follow-up 4 ====================
# count pairs -> seen[value] = count; add seen[need] before inserting

# num of idx pairs i < j with nums[i] + nums[j] == target; count the partners seen
# before adding the num itself. T: O(n), S: O(n)
def count_pairs(nums, target):
    # seen[val] = num of times val appeared so far
    seen = {}
    total = 0
    for val in nums:
        total += seen.get(target - val, 0)
        seen[val] = seen.get(val, 0) + 1
    return total


# ==================== tests ====================


def test(label, nums, target, want):
    ok = two_sum(nums, target) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("first-pair", [1, 2], 3, [0, 1])
    test("later-pair", [5, 1, 2], 3, [1, 2])
    test("equal-values", [3, 3], 6, [0, 1])
    test("not-itself", [3, 1], 6, [])
    test("negative", [-1, 4], 3, [0, 1])
    test("no-pair", [1, 2], 9, [])


main()

# follow-up:
# 1. sorted input -> two pointers from both ends, O(1) space
# 2. all pairs without duplicate pairs -> sort + two pointers, skip equal values
# 3. three nums (LC 15) -> fix one, two pointers on the rest (02-two-pointers/01)
# 4. count pairs -> seen[value] = count; add seen[need] before inserting
# 5. data stream, add / find (LC 170) -> counts[val]; find loops over the keys
