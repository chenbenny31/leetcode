# problem:
# LC 862 Shortest Subarray with Sum at Least K (Hard)
# len of the shortest non-empty subarray with sum >= k, or -1

# clarify:
# negative values -> allowed, so a plain sliding window fails
# no subarray reaches k -> -1
# k >= 1 assumed (given)

# design:
# mono deque
# window fails; monotonic deque of prefix positions


from collections import deque


# shortest subarray with sum >= target, -1 if none
# T: O(n), S: O(n)
def shortest_subarray(nums, target):
    n = len(nums)
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + nums[i]
    # starts still useful, their prefix values increasing front to back
    q = deque()
    best = n + 1
    for end in range(n + 1):
        # the front start is done: a later end only gives a longer subarray
        while q and prefix[end] - prefix[q[0]] >= target:
            best = min(best, end - q.popleft())
        # a later start with a smaller prefix beats the ones behind it
        while q and prefix[q[-1]] >= prefix[end]:
            q.pop()
        q.append(end)
    if best == n + 1:
        return -1
    return best


def test(label, nums, target, want):
    got = shortest_subarray(nums, target)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("negative-inside", [2, -1, 2], 3, 3)
    test("negative-reset", [84, -37, 32, 40, 95], 167, 3)
    test("single", [1, 5, 2], 5, 1)
    test("impossible", [1, -1, 1], 3, -1)


main()


# follow-up:
# 1. positive inputs -> sliding window with a running sum
# 2. related problem -> sliding-window/must/min-size-subarray-sum.py
