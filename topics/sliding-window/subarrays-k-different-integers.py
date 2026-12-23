# problem:
# LC 992 Subarrays with K Different Integers (Hard)
# count the subarrays of nums with exactly k distinct ints

# clarify:
# k above the num of distinct values -> 0
# k = 1 -> atMost(0) is 0: the window empties at every step
# count overflow -> int is enough for n <= 2e4

# design:
# two at-most counts
# subtract the counts of windows with at most k and at most k - 1 values


from collections import Counter


# T: O(n), S: O(n)
def subarrays_with_k_distinct(nums, k):

    def at_most(limit):
        if limit < 0:
            return 0
        left = 0
        count = 0
        freq = Counter()
        for right, x in enumerate(nums):
            freq[x] += 1
            while len(freq) > limit:
                y = nums[left]
                freq[y] -= 1
                if freq[y] == 0:
                    del freq[y]
                left += 1
            count += right - left + 1
        return count
    return at_most(k) - at_most(k - 1)


def test(label, nums, k, want):
    got = subarrays_with_k_distinct(nums, k)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("mixed", [1, 2, 1, 3], 2, 4)
    test("single-value", [7, 7, 7], 1, 6)
    test("k-too-large", [1, 2, 1], 3, 0)
    test("all-distinct", [1, 2, 3], 3, 1)
    test("zero", [1], 0, 0)


main()


# follow-up:
# 1. at most k -> use the helper directly
# 2. exactly k odd numbers -> count windows by odd count
