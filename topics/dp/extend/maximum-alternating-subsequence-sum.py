# problem:
# LC 1911 Maximum Alternating Subsequence Sum
# Maximize alternating plus and minus sum over a subsequence

# clarify:
# first term -> positive

# design:
# two states even / odd; answer = odd


# T: O(n), S: O(1)
def max_alternating_sum(nums):
    # best sum of a picked subsequence of even len / of odd len
    even = 0
    odd = 0
    for num in nums:
        new_odd = max(odd, even + num)
        even = max(even, odd - num)
        odd = new_odd
    return odd


def test(label, nums, want):
    ok = max_alternating_sum(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("alternating", [4, 2, 5], 7)
    test("single", [3], 3)


main()


# follow-up:
# 1. reconstruct -> save chosen parity transitions
# 2. related problem -> dp/must/best-time-stock.py
