# problem:
# LC 321 Create Maximum Number
# Merge subsequences of two digit arrays to form the largest k-digit sequence

# clarify:
# order -> preserve relative order within each input

# design:
# try each split, select by monotonic stack and merge by suffix order


# T: O(k*(m+n+k^2)), S: O(m+n)
def max_number(a, b, k):

    def pick(nums, length):
        drop = len(nums) - length
        stack = []
        for x in nums:
            while stack and drop and stack[-1] < x:
                stack.pop()
                drop -= 1
            stack.append(x)
        return stack[:length]
    best = []
    for take in range(max(0, k - len(b)), min(len(a), k) + 1):
        left = pick(a, take)
        right = pick(b, k - take)
        i = 0
        j = 0
        merged = []
        while len(merged) < k:
            if left[i:] > right[j:]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1
        best = max(best, merged)
    return best


def test(label, a, b, k, want):
    ok = max_number(a, b, k) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("merge", [6, 7], [6, 0, 4], 5, [6, 7, 6, 0, 4])
    test("choose", [1], [9], 1, [9])
    test("skip", [1, 9], [2, 8], 2, [9, 8])


main()


# follow-up:
# 1. long equal prefixes -> precompute suffix comparisons
# 2. related problem -> stack/must/remove-k-digits.py
