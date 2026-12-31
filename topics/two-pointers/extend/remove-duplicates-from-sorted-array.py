# problem:
# LC 26 Remove Duplicates from Sorted Array
# Compact a sorted array in place and return its unique length

# clarify:
# order -> keep first occurrence

# design:
# copy nums[read] if != nums[write - 1]


# T: O(n), S: O(1)
def remove_duplicates(nums):
    write = 0
    for read in range(len(nums)):
        if write == 0 or nums[read] != nums[write - 1]:
            nums[write] = nums[read]
            write += 1
    return write


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    a = [1, 1, 2]
    test("compact", remove_duplicates(a) == 2 and a[:2] == [1, 2], True)
    test("empty", remove_duplicates([]), 0)


main()


# follow-up:
# 1. allow k copies -> compare against write minus k
# 2. related problem -> two-pointers/must/move-zeroes.py
