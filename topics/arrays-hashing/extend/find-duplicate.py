# problem:
# LC 287 Find the Duplicate Number (Medium)
# nums has n + 1 values in [1, n] and one value repeats; find it without modifying
# nums, in O(1) extra space

# clarify:
# how often does it repeat -> possibly many times, not only twice
# may nums change -> no, read only
# value range -> assumed [1, n], not checked

# design:
# Floyd cycle detection
# pos i is a node, nums[i] its next; dup = cycle entry


# n + 1 nums in 1..n, the list is read only
# T: O(n), S: O(1)
def find_duplicate(nums):
    slow = 0
    fast = 0
    while True:
        slow = nums[slow]
        fast = nums[nums[fast]]
        if slow == fast:
            break
    cur = 0
    while cur != slow:
        cur = nums[cur]
        slow = nums[slow]
    return cur


def test(label, nums, want):
    got = find_duplicate(nums)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("lc-ex1", [1, 3, 4, 2, 2], 2)
    test("lc-ex2", [3, 1, 3, 4, 2], 3)
    test("all-same", [3, 3, 3, 3], 3)


main()


# follow-up:
# 1. read-only alternative -> binary search by pigeonhole counts
# 2. binary search instead of Floyd -> search the value, count nums <= mid
# 3. related problem -> linked-list/must/list-cycle-ii.py
