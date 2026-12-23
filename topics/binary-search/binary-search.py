# problem:
# LC 704 Binary Search (Easy)
# idx of target in sorted distinct nums, or -1, in O(log n)

# clarify:
# dup values -> assumed none
# target absent -> -1
# empty input -> -1

# design:
# lower bound
# first idx with nums[idx] >= target, then check it is target


# T: O(log n), S: O(1)
def search(nums, target):
    lo = 0
    hi = len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    if lo < len(nums) and nums[lo] == target:
        return lo
    return -1


def test(label, nums, target, want):
    got = search(nums, target)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("middle", [2, 4, 6, 8], 6, 2)
    test("missing", [2, 4, 6, 8], 5, -1)
    test("single", [3], 3, 0)
    test("empty", [], 3, -1)


main()


# follow-up:
# 1. insertion index -> return lo without equality check
# 2. last match -> search for the first value greater than target
