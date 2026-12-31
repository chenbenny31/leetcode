# problem:
# LC 27 Remove Element
# Remove val in place and return the surviving length

# clarify:
# tail -> ignored

# design:
# copy each retained value to the next write position


# T: O(n), S: O(1)
def remove_element(nums, val):
    write = 0
    for read in range(len(nums)):
        if nums[read] != val:
            nums[write] = nums[read]
            write += 1
    return write


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    a = [1, 2, 1]
    test("remove", remove_element(a, 1) == 1 and a[0] == 2, True)
    test("empty", remove_element([], 1), 0)


main()


# follow-up:
# 1. few matches -> replace matches with the last live element
# 2. related problem -> two-pointers/must/move-zeroes.py
