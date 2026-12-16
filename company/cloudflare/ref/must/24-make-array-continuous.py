# 24 · Fewest Replacements to Make an Array Continuous (Cloudflare question bank,
# PracHub, Hard) — LC 2009. One operation replaces any element with any integer.
# Continuous = all values distinct and max - min == n - 1. Return the fewest ops.
#
# clarify:
# duplicates -> each extra copy must be replaced
# n = 1 -> already continuous, 0


# core idea: pick the final range [low, low + n - 1] starting at some existing value;
# keep every distinct value inside it, replace the rest. Two pointers on sorted uniques
# T: O(n log n), S: O(n)
def min_operations(nums):
    n = len(nums)
    vals = sorted(set(nums))
    best = 0
    right = 0
    for left in range(len(vals)):
        while right < len(vals) and vals[right] <= vals[left] + n - 1:
            right += 1
        best = max(best, right - left)
    return n - best


def test(label, nums, want):
    print(label, "PASS" if min_operations(nums) == want else "FAIL")


def main():
    test("already-continuous", [4, 2, 5, 3], 0)
    test("one-gap", [1, 2, 3, 5, 6], 1)
    test("spread-out", [1, 10, 100, 1000], 3)
    test("duplicates", [1, 1, 1], 2)


main()

# follow-up:
# 1. which values to change -> the ones outside the best window, plus extra copies
