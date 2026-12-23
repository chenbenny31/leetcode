# problem:
# LC 1570 Dot Product of Two Sparse Vectors (Medium)
# store a mostly-zero vector compactly and compute its dot product with another vector
# of the same length

# clarify:
# all zeros -> empty list, product 0
# negative values -> fine, only exact zeros are skipped
# lengths differ -> not expected (LC), not checked

# design:
# non-zero pairs
# keep (index, value) of the non-zeros only; two pointers over both lists


# T: O(n) build, O(a + b) dot; S: O(a) for a non-zeros
class SparseVector:
    def __init__(self, nums):
        self.pairs = []
        for i, x in enumerate(nums):
            if x:
                self.pairs.append((i, x))

    def dotProduct(self, other):
        i = 0
        j = 0
        total = 0
        while i < len(self.pairs) and j < len(other.pairs):
            a, x = self.pairs[i]
            b, y = other.pairs[j]
            if a == b:
                total += x * y
                i += 1
                j += 1
            elif a < b:
                i += 1
            else:
                j += 1
        return total


def test(label, a, b, want):
    got = SparseVector(a).dotProduct(SparseVector(b))
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("overlap", [1, 0, 0, 2, 3], [0, 3, 0, 4, 0], 8)
    test("disjoint", [1, 0, 2], [0, 5, 0], 0)
    test("all-zero", [0, 0, 0], [1, 2, 3], 0)


main()


# follow-up:
# 1. one dense input -> index it at the sparse positions
# 2. very uneven sizes -> probe the smaller set in a hash map
