# problem:
# LC 2104 Sum of Subarray Ranges (Medium)
# sum of (max - min) over all contiguous subarrays

# clarify:
# equal values -> each subarray's min is counted once (>= pops)
# negative values -> fine; the maxes are the mins of -nums
# single element -> 0

# design:
# monotonic stack
# sum contributions as maxima and subtract contributions as minima


# T: O(n), S: O(n)
def sub_array_ranges(nums):

    def contribution(sign):
        stack = []
        total = 0
        for right in range(len(nums) + 1):
            while stack:
                if right < len(nums) and sign * nums[stack[-1]] < sign * nums[right]:
                    break
                mid = stack.pop()
                left = stack[-1] if stack else -1
                total += nums[mid] * (mid - left) * (right - mid)
            stack.append(right)
        return total
    return contribution(-1) - contribution(1)


def test(label, nums, want):
    got = sub_array_ranges(nums)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("single", [5], 0)
    test("equal", [2, 2, 2], 0)
    test("negatives", [-1, 3, -2], 14)
    test("increasing", [1, 2, 3], 4)


main()


# follow-up:
# 1. minima only -> use one pass
# 2. stream -> maintain counts of suffix extrema
