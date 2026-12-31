# problem:
# LC 278 First Bad Version
# Find the first bad release in versions 1 through n

# clarify:
# predicate -> monotone, all good returns n + 1

# design:
# binary search for the first true


# Versions 1..n. Once is_bad is true it stays true. Return n + 1 if all are good.
# T: O(log(n+1)), S: O(1)
def first_bad_version(n, is_bad):
    lo = 1
    hi = n + 1
    while lo < hi:
        mid = (lo + hi) // 2
        if not is_bad(mid):
            lo = mid + 1
        else:
            hi = mid
    return lo


def test(label, n, first_bad, want):
    got = first_bad_version(n, lambda i: i >= first_bad)
    print(label, "PASS" if got == want else "FAIL")


def main():
    test("first-bad", 5, 3, 3)
    test("all-good", 2, 3, 3)


main()


# follow-up:
# 1. unknown range -> double the upper bound first
# 2. related problem -> binary-search/must/first-last-position.py
