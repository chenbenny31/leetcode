# problem:
# LC 1438 Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit
# Find longest window whose maximum minus minimum is at most limit

# clarify:
# limit -> inclusive

# design:
# max and min deques, shrink left


from collections import deque


# T: O(n), S: O(n)
def longest_within_limit(nums, limit):
    # positions, values decreasing / increasing front to back
    max_q = deque()
    min_q = deque()
    best = 0
    left = 0
    for right in range(len(nums)):
        while max_q and nums[max_q[-1]] <= nums[right]:
            max_q.pop()
        max_q.append(right)
        while min_q and nums[min_q[-1]] >= nums[right]:
            min_q.pop()
        min_q.append(right)

        while nums[max_q[0]] - nums[min_q[0]] > limit:
            left += 1
            if max_q[0] < left:
                max_q.popleft()
            if min_q[0] < left:
                min_q.popleft()
        best = max(best, right - left + 1)
    return best


def test(label, nums, limit, want):
    ok = longest_within_limit(nums, limit) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("shrink", [1, 4, 5], 1, 2)
    test("equal", [2, 2], 0, 2)
    test("suffix", [4, 1, 2], 1, 2)


main()


# follow-up:
# 1. count all -> add current valid window length each step
# 2. related problem -> sliding-window/must/sliding-window-max.py
