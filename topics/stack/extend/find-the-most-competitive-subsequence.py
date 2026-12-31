# problem:
# LC 1673 Find the Most Competitive Subsequence
# Return the smallest lexicographic subsequence of length k

# clarify:
# order -> preserved

# design:
# spend the deletion budget on larger stack tops


# T: O(n), S: O(n)
def most_competitive(nums, k):
    drop = len(nums) - k
    stack = []
    for x in nums:
        while drop and stack and stack[-1] > x:
            stack.pop()
            drop -= 1
        stack.append(x)
    return stack[:k]


def test(label, nums, k, want):
    ok = most_competitive(nums, k) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("drop", [3, 5, 2, 6], 2, [2, 6])
    test("equal", [2, 2], 1, [2])


main()


# follow-up:
# 1. largest -> pop smaller values instead
# 2. related problem -> stack/must/remove-k-digits.py
