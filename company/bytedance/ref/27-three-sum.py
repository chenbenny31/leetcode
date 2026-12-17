# 27 · 3Sum (LC 15, Medium) — Two pointers
# Adapted from select/py/must/02-two-pointers/01-three-sum.py
# return every unique triplet [a, b, c] of values at different idxs with a + b + c == 0
#
# clarify:
# unique -> by values: [-1, 0, 1] once even if values repeat
# order -> each triplet ascending; triplets in any order (the test sorts)
# fewer than 3 nums -> []


# T: O(n^2), S: O(n) for the sorted copy
# core idea: fix one value, scan pairs with two pointers and skip duplicates.
def three_sum(nums):
    nums = sorted(nums)
    n = len(nums)
    out = []
    for i in range(n - 2):
        # 1. Fix the first value once, even if it occurs several times.
        first = nums[i]
        if first > 0:
            break
        if i > 0 and first == nums[i - 1]:
            continue

        # 2. Find pairs in the remaining suffix.
        left = i + 1
        right = n - 1
        while left < right:
            total = first + nums[left] + nums[right]
            if total < 0:
                left += 1
                continue
            if total > 0:
                right -= 1
                continue

            # 3. Skip repeated left values to avoid duplicate triples.
            out.append([first, nums[left], nums[right]])
            left += 1
            right -= 1
            while left < right and nums[left] == nums[left - 1]:
                left += 1
    return out


# ==================== tests ====================


def test(label, nums, want):
    ok = sorted(three_sum(nums)) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("too-short", [0, 0], [])
    test("none", [1, 2, 3], [])
    test("one", [-1, 0, 1], [[-1, 0, 1]])
    test("zeros-once", [0, 0, 0, 0], [[0, 0, 0]])
    test("dup-in-triplet", [-1, -1, 2], [[-1, -1, 2]])
    test("dup-fixed", [-1, -1, 0, 1], [[-1, 0, 1]])
    test("two-triplets", [-2, 0, 1, 1, 2], [[-2, 0, 2], [-2, 1, 1]])


main()

# follow-up:
# 1. Return index triples instead of unique value triples.
