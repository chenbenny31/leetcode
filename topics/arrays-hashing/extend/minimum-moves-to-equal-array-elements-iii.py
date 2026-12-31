# problem:
# LC 3736 Minimum Moves to Equal Array Elements III
# Minimize increments by one to make all elements equal

# clarify:
# allowed operation -> raise one value by one

# design:
# raise all values to the largest existing value


# T: O(n), S: O(1)
def min_moves(nums):
    return max(nums) * len(nums) - sum(nums)


def test(label, nums, want):
    ok = min_moves(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("mixed", [1, 4, 4], 3)
    test("equal", [2, 2], 0)


main()


# follow-up:
# 1. allow decrements -> minimize distance to the median
# 2. related problem -> bit-math-matrix/extend/min-moves-equal-array-ii.py
