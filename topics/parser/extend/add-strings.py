# problem:
# LC 415 Add Strings (Easy)
# add two non-negative decimal strs without converting them to ints

# clarify:
# different lens -> the finished str adds nothing
# final carry -> one extra digit: "99" + "1" = "100"
# huge inputs -> fine, added digit by digit
# leading zeros -> none in the input (given); not stripped

# design:
# digit walk with carry
# two ptrs from the right with carry


# base 10 for LC 415, base 2 for LC 67
# T: O(m+n), S: O(max(m,n))
def add_strings(a, b, base=10):
    i = len(a) - 1
    j = len(b) - 1
    carry = 0
    out = []
    while i >= 0 or j >= 0 or carry:
        total = carry
        if i >= 0:
            total += ord(a[i]) - ord("0")
            i -= 1
        if j >= 0:
            total += ord(b[j]) - ord("0")
            j -= 1
        carry = total // base
        out.append(chr(ord("0") + total % base))
    out.reverse()
    return "".join(out)


def test(label, a, b, want):
    got = add_strings(a, b)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("different-lengths", '456', '77', '533')
    test("final-carry", '99', '1', '100')
    test("zeros", '0', '0', '0')


main()


# follow-up:
# 1. binary strings -> change the carry base to two
# 2. related problem -> bit-math-matrix/must/multiply-strings.py
