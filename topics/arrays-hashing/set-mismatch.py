# problem:
# LC 645 Set Mismatch (Easy)
# nums should hold 1..n, but one value was overwritten by a copy of another
# return [duplicate, missing]

# clarify:
# exactly one dup and one missing -> yes
# sorted input? -> no
# may modify input? -> yes; signs are changed in place

# design:
# mark seen values by sign
# value v negates idx v - 1; second visit = dup, idx left positive = missing


# T: O(n), S: O(1)
def find_error_nums(nums):
    for x in nums:
        i = abs(x) - 1
        if nums[i] < 0:
            duplicate = i + 1
        else:
            nums[i] = -nums[i]
    for i, x in enumerate(nums):
        if x > 0:
            return [duplicate, i + 1]


def test(label, nums, want):
    got = find_error_nums(nums)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("middle", [1, 2, 2, 4], [2, 3])
    test("missing-first", [3, 2, 3], [3, 1])
    test("missing-last", [1, 1], [1, 2])


main()


# follow-up:
# 1. read-only input -> XOR both ranges and partition by lowest set bit
# 2. multiple errors -> count occurrences in buckets
