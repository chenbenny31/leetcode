# problem:
# LC 1899 Merge Triplets to Form Target Triplet
# Decide if coordinate-wise maximums can produce target

# clarify:
# overshoot -> irreversible

# design:
# drop triplets above target, max the rest


# T: O(n), S: O(1)
def merge_triplets(triplets, target):
    best = [0, 0, 0]
    for a, b, c in triplets:
        if a > target[0] or b > target[1] or c > target[2]:
            continue
        best[0] = max(best[0], a)
        best[1] = max(best[1], b)
        best[2] = max(best[2], c)
    return best == target


def test(label, triplets, target, want):
    ok = merge_triplets(triplets, target) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("possible", [[1, 2, 1], [2, 1, 2]], [2, 2, 2], True)
    test("exceeds", [[3, 2, 2]], [2, 2, 2], False)


main()


# follow-up:
# 1. more dimensions -> track coverage with a bitmask
# 2. related problem -> intervals-greedy/must/hand-of-straights.py
