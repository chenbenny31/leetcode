# problem:
# LC 1891 Cutting Ribbons
# Maximize integer piece length for at least k equal pieces

# clarify:
# impossible -> 0

# design:
# last feasible len in [0, max]; lo = 0 means "none"


# longest len that yields at least k pieces
# T: O(n*log(max+1)), S: O(1)
def max_ribbon_len(ribbons, k):
    lo = 0
    hi = max(ribbons)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        pieces = 0
        for ribbon in ribbons:
            pieces += ribbon // mid
        if pieces >= k:
            lo = mid
        else:
            hi = mid - 1
    return lo


def test(label, ribbons, k, want):
    ok = max_ribbon_len(ribbons, k) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("cut", [5, 4], 3, 2)
    test("impossible", [1], 3, 0)


main()


# follow-up:
# 1. cut waste -> include kerf in each piece count
# 2. related problem -> binary-search/must/koko-bananas.py
