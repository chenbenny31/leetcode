# problem:
# LC 354 Russian Doll Envelopes (Hard)
# an envelope fits in another only if both sides are strictly smaller;
# return the longest nesting chain

# clarify:
# equal width or equal height -> cannot nest
# identical envelopes -> chain of 1
# rotation -> not allowed
# empty input -> 0

# design:
# sort + strict LIS
# sort width asc, height DESC on ties; LIS on the heights


# T: O(n log n), S: O(n)
def max_envelopes(envelopes):
    # equal widths come tallest first, so they never chain
    order = sorted(envelopes, key=lambda e: (e[0], -e[1]))
    tails = []
    for _, height in order:
        lo = 0
        hi = len(tails)
        while lo < hi:
            mid = (lo + hi) // 2
            if tails[mid] < height:
                lo = mid + 1
            else:
                hi = mid
        if lo == len(tails):
            tails.append(height)
        else:
            tails[lo] = height
    return len(tails)


def test(label, envelopes, want):
    got = max_envelopes(envelopes)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("chain", [[4, 5], [4, 6], [6, 7], [2, 3]], 3)
    test("same-width", [[1, 3], [1, 4], [1, 5]], 1)
    test("equal", [[2, 2], [2, 2]], 1)
    test("empty", [], 0)


main()


# follow-up:
# 1. recover chain -> store predecessor indices with tails
# 2. related problem -> dp/must/longest-increasing-subsequence.py
