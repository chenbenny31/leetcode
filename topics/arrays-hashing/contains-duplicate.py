# problem:
# LC 217 Contains Duplicate (Easy)
# return true if any value appears at least twice in nums

# clarify:
# empty or single element -> false
# negative values -> ok, set keys
# may modify input? -> not needed; sorting would give O(1) extra space

# design:
# hash set of seen values
# the first value already in the set is a duplicate


# T: O(n), S: O(n)
def contains_duplicate(nums):
    seen = set()
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False


def test(label, nums, want):
    got = contains_duplicate(nums)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("dup", [3, 1, 3], True)
    test("distinct", [1, 2, 3], False)
    test("negative-dup", [-4, 0, -4], True)
    test("empty", [], False)


main()


# follow-up:
# 1. nearby only -> remember the last index
# 2. bounded values -> use a bitmap
