# problem:
# LC 503 Next Greater Element II (Medium)
# for each element of the circular array nums, return the first greater value after it,
# wrapping around, or -1

# clarify:
# empty nums -> return []
# equal values -> not greater
# the max element -> -1

# design:
# monotonic stack over two passes
# loop i over 2n, idx i % n


# LC 503: next greater value, the array wraps around; -1 if none
# T: O(n), S: O(n)
def next_greater_circular(nums):
    n = len(nums)
    answer = [-1] * n
    waiting = []
    # the second lap only answers idxs still waiting; it pushes nothing new
    for i in range(2 * n):
        x = nums[i % n]
        while waiting and nums[waiting[-1]] < x:
            answer[waiting.pop()] = x
        if i < n:
            waiting.append(i)
    return answer


def test(label, nums, want):
    got = next_greater_circular(nums)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("wrap-around", [2, 1, 3, 1], [3, 3, -1, 2])
    test("equal-values", [5, 5], [-1, -1])
    test("single", [7], [-1])
    test("empty", [], [])


main()


# follow-up:
# 1. linear array -> scan once instead of twice
# 2. related problem -> stack/must/daily-temperatures.py
