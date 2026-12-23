# problem:
# LC 765 Couples Holding Hands (Hard)
# fewest swaps so each couple (2k, 2k + 1) sits in seats (2i, 2i + 1)

# clarify:
# row -> a permutation of 0..n-1 with n even
# order inside a couple -> either may sit left
# swap -> any two people, not just neighbours
# input -> the caller's row is unchanged

# design:
# greedy swaps with a seat map
# per seat pair, swap the left person's partner into the right seat


# T: O(n), S: O(n)
def min_swaps_couples(row):
    row = row[:]
    pos = {}
    for i, person in enumerate(row):
        pos[person] = i
    swaps = 0
    for i in range(0, len(row), 2):
        partner = row[i] ^ 1
        j = pos[partner]
        if j != i + 1:
            row[j], row[i + 1] = row[i + 1], row[j]
            pos[row[j]] = j
            pos[partner] = i + 1
            swaps += 1
    return swaps


def test(label, row, want):
    got = min_swaps_couples(row)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("seated", [0, 1, 3, 2], 0)
    test("three-cycle", [0, 2, 3, 4, 5, 1], 2)
    test("two-cycles", [1, 2, 0, 3, 5, 6, 4, 7], 2)


main()


# follow-up:
# 1. recover swaps -> append swapped seat indices
# 2. count only -> unite couples sharing a seat pair
