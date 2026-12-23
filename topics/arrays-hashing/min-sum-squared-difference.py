# problem:
# LC 2333 Minimum Sum of Squared Difference (Medium)
# min sum of (nums1[i] - nums2[i])^2 with at most k1 +1/-1 changes to nums1, k2 to nums2

# clarify:
# which array takes a change -> irrelevant; only the gaps and k1 + k2 matter
# more changes than the total gap -> 0, the rest stay unused

# design:
# bucket gaps
# lowering the largest gap saves most -> level the gap counts from the top


from collections import Counter


# T: O(n + D) for max gap D, S: O(n + D)
def min_sum_square_diff(nums1, nums2, k1, k2):
    gaps = [abs(a - b) for a, b in zip(nums1, nums2)]
    freq = Counter(gaps)
    budget = k1 + k2
    total = 0
    for gap in range(max(gaps, default=0), 0, -1):
        moved = min(freq[gap], budget)
        budget -= moved
        freq[gap - 1] += moved
        total += (freq[gap] - moved) * gap * gap
    return total


def test(label, nums1, nums2, k1, k2, want):
    got = min_sum_square_diff(nums1, nums2, k1, k2)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("level-top", [1, 4, 10], [1, 1, 1], 3, 2, 25)
    test("tie-split", [5, 5], [0, 0], 1, 2, 25)
    test("enough-ops", [1, 2], [2, 4], 1000000000, 1000000000, 0)


main()


# follow-up:
# 1. large gaps -> binary search the smallest feasible cap
# 2. weighted cost -> heap of marginal savings
