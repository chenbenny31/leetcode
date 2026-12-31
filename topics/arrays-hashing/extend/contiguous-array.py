# problem:
# LC 525 Contiguous Array
# Longest subarray with equal counts of zeros and ones

# clarify:
# input -> binary

# design:
# store the earliest position of each running balance


# T: O(n), S: O(n)
def find_max_length(nums):
    first = {0: -1}
    balance = 0
    best = 0
    for i, x in enumerate(nums):
        balance += 1 if x else -1
        if balance in first:
            best = max(best, i - first[balance])
        else:
            first[balance] = i
    return best


def test(label, nums, want):
    ok = find_max_length(nums) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("balanced", [0, 1, 0], 2)
    test("uniform", [1, 1], 0)


main()


# follow-up:
# 1. all such windows -> add frequencies of earlier balances
# 2. related problem -> arrays-hashing/must/subarray-sum-k.py
