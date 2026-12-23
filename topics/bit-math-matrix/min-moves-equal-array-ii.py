# problem:
# LC 462 Minimum Moves to Equal Array Elements II (Medium)
# fewest +1 / -1 moves on single elements to make all elements equal

# clarify:
# even count -> either middle value gives the same total, the upper one is used
# may nums change -> no, it is taken by value
# empty input -> assumed n >= 1

# design:
# move to the median: any step off it costs at least as much as it saves


# T: O(n log n), S: O(n) for the copy
def min_moves(nums):
    if not nums:
        return 0
    median = sorted(nums)[len(nums) // 2]
    total = 0
    for x in nums:
        total += abs(x - median)
    return total


def test(label, nums, want):
    got = min_moves(nums)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("outlier", [1, 2, 100], 99)
    test("even-count", [1, 2, 3, 4], 4)
    test("negatives", [-5, 0, 5], 10)
    test("single", [7], 0)
    test("empty", [], 0)


main()


# follow-up:
# 1. linear expected time -> quickselect the median
# 2. weighted moves -> select the weighted median
