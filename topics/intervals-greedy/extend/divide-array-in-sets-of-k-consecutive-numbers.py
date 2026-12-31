# problem:
# LC 1296 Divide Array in Sets of K Consecutive Numbers
# Can all values be grouped into runs of exactly k consecutive numbers

# clarify:
# duplicate values -> different copies

# design:
# start every remaining copy of the smallest value together


from collections import Counter


# T: O(n*log(n)), S: O(n)
def is_possible_divide(nums, k):
    counts = Counter(nums)
    for x in sorted(counts):
        need = counts[x]
        if need:
            for y in range(x, x + k):
                if counts[y] < need:
                    return False
                counts[y] -= need
    return True


def test(label, nums, k, want):
    ok = is_possible_divide(nums, k) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("pairs", [1, 2, 2, 3], 2, True)
    test("gap", [1, 3], 2, False)


main()


# follow-up:
# 1. stream sorted values -> track runs waiting for the next number
# 2. related problem -> intervals-greedy/must/hand-of-straights.py
