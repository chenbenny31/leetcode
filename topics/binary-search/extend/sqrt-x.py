# problem:
# LC 69 Sqrt X
# Return the integer square root of a nonnegative integer

# clarify:
# rounding -> floor

# design:
# binary search for the first r with r * r > val


# val >= 0. C++: long long for mid * mid
# T: O(log(n+1)), S: O(1)
def int_sqrt(val):
    lo = 0
    hi = val + 1
    while lo < hi:
        mid = (lo + hi) // 2
        if mid * mid <= val:
            lo = mid + 1
        else:
            hi = mid
    return lo - 1


def test(label, val, want):
    ok = int_sqrt(val) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("floor", 8, 2)
    test("zero", 0, 0)


main()


# follow-up:
# 1. avoid overflow -> compare mid with x // mid for mid > 0
# 2. related problem -> bit-math-matrix/must/pow-x-n.py
