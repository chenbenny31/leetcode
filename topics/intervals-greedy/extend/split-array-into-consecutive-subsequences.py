# problem:
# LC 659 Split Array into Consecutive Subsequences
# Split sorted integers into runs of length at least three

# clarify:
# duplicates -> each copy used once

# design:
# extend a run ending at val - 1 first


# nums sorted
# T: O(n), S: O(n)
def is_possible(nums):
    # left[val] = copies not used yet
    left = {}
    for val in nums:
        left[val] = left.get(val, 0) + 1
    # ends[val] = runs that end at val
    ends = {}
    for val in nums:
        if left[val] == 0:
            continue
        left[val] -= 1
        if ends.get(val - 1, 0) > 0:
            ends[val - 1] -= 1
            ends[val] = ends.get(val, 0) + 1
        elif left.get(val + 1, 0) > 0 and left.get(val + 2, 0) > 0:
            left[val + 1] -= 1
            left[val + 2] -= 1
            ends[val + 2] = ends.get(val + 2, 0) + 1
        else:
            return False
    return True


def test(label, nums, want):
    ok = is_possible(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("split", [1, 2, 3, 3, 4, 5], True)
    test("short", [1, 2], False)
    test("chain", [1, 2, 3, 4], True)


main()


# follow-up:
# 1. longer minimum -> reserve a full initial run
# 2. related problem -> intervals-greedy/must/hand-of-straights.py
