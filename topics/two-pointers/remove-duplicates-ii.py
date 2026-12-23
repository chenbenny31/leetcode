# problem:
# LC 80 Remove Duplicates from Sorted Array II (Medium)
# sorted nums: keep each value at most twice, in place; return the new len

# clarify:
# input sorted -> yes
# extra space -> O(1)
# content past the new len -> ignored
# empty array -> 0

# design:
# read / write pointers
# keep a value unless it equals the one written 2 places back


# T: O(n), S: O(1)
def remove_duplicates(nums):
    write = 0
    for x in nums:
        if write < 2 or nums[write - 2] != x:
            nums[write] = x
            write += 1
    return write


def test(label, nums, want):
    got = nums[:remove_duplicates(nums)]
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("triple", [1, 1, 1, 2, 2, 3], [1, 1, 2, 2, 3])
    test("long-run", [0, 0, 0, 0, 1], [0, 0, 1])
    test("no-change", [4, 5], [4, 5])
    test("empty", [], [])


main()


# follow-up:
# 1. keep at most k copies -> compare with nums[write - k], condition write < k
# 2. allow k copies -> compare with nums[write - k] when k > 0
# 3. unsorted -> count each value in a dict
