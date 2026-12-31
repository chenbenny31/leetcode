# problem:
# LC 370 Range Addition
# Apply inclusive range increments to an initially zero array

# clarify:
# indices -> zero-based

# design:
# store changes at start and end plus one, then accumulate


# T: O(n+q), S: O(n)
def get_modified_array(length, updates):
    res = [0] * length
    for left, right, delta in updates:
        res[left] += delta
        if right + 1 < length:
            res[right + 1] -= delta
    for i in range(1, length):
        res[i] += res[i - 1]
    return res


def test(label, length, updates, want):
    ok = get_modified_array(length, updates) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("overlap", 3, [[0, 1, 3], [1, 2, -1]], [3, 2, -1])
    test("none", 1, [], [0])


main()


# follow-up:
# 1. online reads -> Fenwick tree of deltas
# 2. related problem -> intervals-greedy/must/car-pooling.py
