# LC 283 Move Zeroes (Easy) — read / write pointers, swap forward
# move all 0s to the end in place, keep order of non-zero values
#
# clarify:
# in place? -> yes, no copy of the array
# order of non-zeros -> kept
# negative values -> ok, only 0 is special
# min num of writes? -> not required here


# core idea: swap each non-zero into the next write slot; nums[write..] ends all 0
# T: O(n), S: O(1)
def move_zeroes(nums):
    # nums[0..write) = non-zeros seen so far, in order
    write = 0
    for read in range(len(nums)):
        if nums[read] != 0:
            nums[write], nums[read] = nums[read], nums[write]
            write += 1


# ==================== follow-up 1 ====================
# remove all copies of val (LC 27) -> same write ptr, copy, not swap; return write

# T: O(n), S: O(1); the answer is nums[0..write)
def remove_element(nums, val):
    write = 0
    for read in range(len(nums)):
        if nums[read] != val:
            nums[write] = nums[read]
            write += 1
    return write


# ==================== follow-up 2 ====================
# remove dups from sorted array (LC 26) -> copy nums[read] if != nums[write - 1]

# T: O(n), S: O(1); the answer is nums[0..write)
def remove_duplicates(nums):
    write = 0
    for read in range(len(nums)):
        if write == 0 or nums[read] != nums[write - 1]:
            nums[write] = nums[read]
            write += 1
    return write


# ==================== follow-up 3 ====================
# fewest writes -> copy non-zeros forward if the slots differ, then zero the tail

# T: O(n), S: O(1)
def move_zeroes_min_writes(nums):
    write = 0
    for read in range(len(nums)):
        if nums[read] != 0:
            if write != read:
                nums[write] = nums[read]
            write += 1
    for i in range(write, len(nums)):
        if nums[i] != 0:
            nums[i] = 0


# ==================== tests ====================


def test(label, nums, want):
    move_zeroes(nums)
    print(label, "PASS" if nums == want else "FAIL")


def main():
    test("mixed", [0, 1, 0, 2, 3], [1, 2, 3, 0, 0])
    test("all-zero", [0, 0], [0, 0])
    test("no-zero", [4, -1], [4, -1])


main()

# follow-up:
# 1. remove all copies of val (LC 27) -> same write ptr, copy, not swap; return write
# 2. remove dups from sorted array (LC 26) -> copy nums[read] if != nums[write - 1]
# 3. fewest writes -> copy non-zeros forward if the slots differ, then zero the tail
