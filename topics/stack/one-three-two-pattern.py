# problem:
# LC 456 132 Pattern (Medium)
# is there i < j < k with nums[i] < nums[k] < nums[j]?

# clarify:
# fewer than 3 elements -> false
# equal values -> do not count, both inequalities are strict
# INT_MIN values -> ok, the "none yet" mark is LLONG_MIN

# design:
# right-to-left monotonic stack
# scan from the right, keep the largest "2"; anything below it is a "1"


# T: O(n), S: O(n)
def find_132_pattern(nums):
    stack = []
    second = -float("inf")
    for x in reversed(nums):
        if x < second:
            return True
        while stack and stack[-1] < x:
            second = stack.pop()
        stack.append(x)
    return False


def test(label, nums, want):
    got = find_132_pattern(nums)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("basic", [1, 3, 2], True)
    test("low-before-peak", [3, 5, 0, 4], True)
    test("increasing", [1, 2, 3, 4], False)
    test("equal-values", [2, 2, 2], False)


main()


# follow-up:
# 1. return indices -> store stack indices and the last popped pair
# 2. strictly increasing triple -> maintain two smallest tails
