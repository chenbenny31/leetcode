# problem:
# LC 448 Find All Numbers Disappeared in an Array (Easy)
# nums has n values in [1, n]; return every value in [1, n] that does not appear,
# in O(n) time and O(1) extra space

# clarify:
# may nums change -> yes, signs are flipped and not restored
# dup values -> the slot is negated only once
# output order -> ascending
# nothing missing -> []

# design:
# sign marking
# negate the slot for each seen value, then report slots still positive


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


def test(label, nums, want):
    got = find_disappeared(nums)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("lc-ex1", [4, 3, 2, 7, 8, 2, 3, 1], [5, 6])
    test("duplicate", [1, 1], [2])


main()


# follow-up:
# 1. restore input -> take absolute values after collecting gaps
# 2. related problem -> arrays-hashing/must/first-missing-positive.py
