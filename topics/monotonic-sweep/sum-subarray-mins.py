# problem:
# LC 907 Sum of Subarray Minimums (Medium)
# sum of min over all contiguous subarrays, mod 1e9 + 7

# clarify:
# equal values -> each subarray is counted once (>= pops)
# values -> positive (given), so the end sentinel 0 flushes the stack
# empty input -> 0

# design:
# monotonic stack
# arr[mid] is the min of (mid - left) * (right - mid) subarrays


# T: O(n), S: O(n)
def sum_subarray_mins(arr):
    stack = []
    total = 0
    for right in range(len(arr) + 1):
        while stack and (right == len(arr) or arr[stack[-1]] >= arr[right]):
            mid = stack.pop()
            left = stack[-1] if stack else -1
            total += arr[mid] * (mid - left) * (right - mid)
        stack.append(right)
    return total % 1_000_000_007


def test(label, arr, want):
    ok = sum_subarray_mins(arr) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("single", [7], 7)
    test("ties", [2, 2, 2], 12)
    test("large", [30000] * 30000, 449905500)


main()


# follow-up:
# 1. subarray maximums -> reverse the stack comparison
# 2. range sum -> subtract minimum contributions from maximums
