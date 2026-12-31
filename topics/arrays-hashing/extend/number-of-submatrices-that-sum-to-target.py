# problem:
# LC 1074 Number of Submatrices That Sum to Target
# Count nonempty rectangular submatrices with given sum

# clarify:
# negative values -> allowed

# design:
# collapse each row band into column sums and count matching prefixes


from collections import Counter


# T: O(m^2*n), S: O(n)
def num_submatrix_sum_target(matrix, target):
    n = len(matrix[0])
    total = 0
    for top in range(len(matrix)):
        sums = [0] * n
        for bottom in range(top, len(matrix)):
            prefix = 0
            freq = Counter({0: 1})
            for j in range(n):
                sums[j] += matrix[bottom][j]
                prefix += sums[j]
                total += freq[prefix - target]
                freq[prefix] += 1
    return total


def test(label, matrix, target, want):
    ok = num_submatrix_sum_target(matrix, target) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("row", [[1, -1]], 0, 1)
    test("column", [[0], [0]], 0, 3)


main()


# follow-up:
# 1. tall input -> fix column pairs instead
# 2. related problem -> arrays-hashing/must/subarray-sum-k.py
