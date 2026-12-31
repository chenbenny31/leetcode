# problem:
# LC 398 Random Pick Index (Medium)
# pick(target): return a random idx i with nums[i] == target, each equally likely

# clarify:
# target present? -> yes, guaranteed
# dups -> that is the point: uniform over all matching idx

# design:
# reservoir sampling
# reservoir over the matches


import random


# -1 if target is absent
# T: O(n), S: O(1)
def pick_position(nums, target):
    seen = 0
    picked = -1
    for i in range(len(nums)):
        if nums[i] == target:
            seen += 1
            if random.randint(1, seen) == 1:
                picked = i
    return picked


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    test("unique", pick_position([1, 2], 2), 1)
    test("either", pick_position([1, 1], 1) in (0, 1), True)


main()


# follow-up:
# 1. many queries -> index positions by value
# 2. O(1) extra space -> reservoir: k-th match replaces the pick with prob 1 / k
# 3. related problem -> design/must/shuffle-an-array.py
