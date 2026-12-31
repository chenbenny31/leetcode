# problem:
# LC 60 Permutation Sequence
# Return the kth lexicographic permutation of 1 through n as a string

# clarify:
# rank -> one-based, n <= 9

# design:
# pick each digit by k // (n - 1)!


# T: O(n^2), S: O(n)
def get_permutation(n, k):
    # digits still unused, in order
    digits = []
    for d in range(1, n + 1):
        digits.append(str(d))
    # fact = (n - 1)! = num of permutations that share one first digit
    fact = 1
    for i in range(2, n):
        fact *= i
    # 0-indexed from here
    k -= 1
    out = []
    for left in range(n - 1, -1, -1):
        out.append(digits.pop(k // fact))
        k = k % fact
        if left > 0:
            fact //= left
    return "".join(out)


def test(label, n, k, want):
    ok = get_permutation(n, k) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("third", 3, 3, '213')
    test("single", 1, 1, '1')


main()


# follow-up:
# 1. inverse rank -> count smaller unused digits times block size
# 2. related problem -> backtracking/must/permutations.py
