# problem:
# LC 442 Find All Duplicates in an Array (Medium)
# n values in 1..n, each appears once or twice; return those that appear twice

# clarify:
# extra space -> O(1) besides the output
# may modify input? -> yes; signs are changed in place
# output order -> order of the second occurrence

# design:
# mark seen values by sign
# value v flips the sign at idx v - 1; already negative = v seen before


# T: O(n), S: O(1) — besides the output
def find_duplicates(nums):
    res = []
    for x in nums:
        i = abs(x) - 1
        if nums[i] < 0:
            res.append(i + 1)
        else:
            nums[i] = -nums[i]
    return res


def test(label, nums, want):
    got = find_duplicates(nums)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("two-dups", [4, 3, 2, 1, 2, 3], [2, 3])
    test("no-dups", [2, 1, 3], [])
    test("single", [1], [])


main()


# follow-up:
# 1. preserve input -> restore absolute values after marking
# 2. missing values -> collect positive positions
