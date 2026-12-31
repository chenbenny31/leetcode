# problem:
# LC 904 Fruit Into Baskets (Medium)
# longest contiguous run of trees holding at most 2 distinct fruit types

# clarify:
# empty fruits -> return 0
# one type only -> return n
# which two types -> any; only the len is returned

# design:
# sliding window
# window with at most 2 types; shrink from the left while 3 are inside


from collections import Counter


# T: O(n), S: O(1)
def total_fruit(fruits):
    freq = Counter()
    left = 0
    best = 0
    for right, x in enumerate(fruits):
        freq[x] += 1
        while len(freq) > 2:
            y = fruits[left]
            freq[y] -= 1
            if not freq[y]:
                del freq[y]
            left += 1
        best = max(best, right - left + 1)
    return best


def test(label, fruits, want):
    got = total_fruit(fruits)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("two-types", [1, 1, 2, 2], 4)
    test("third-type-restarts", [1, 2, 2, 3, 3, 3], 5)
    test("single", [7], 1)
    test("empty", [], 0)


main()


# follow-up:
# 1. k baskets -> shrink whenever distinct count exceeds k
# 2. return interval -> save endpoints on each improvement
