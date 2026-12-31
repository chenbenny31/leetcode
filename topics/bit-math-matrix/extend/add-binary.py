# problem:
# LC 67 Add Binary
# Return the binary sum of two binary strings

# clarify:
# leading zeros -> inputs are canonical

# design:
# two ptrs from the right with carry


# T: O(m+n), S: O(m+n)
def add_binary(a, b):
    base = 2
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
    ok = add_binary(a, b) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("carry", '11', '1', '100')
    test("zero", '0', '0', '0')


main()


# follow-up:
# 1. decimal digits -> change carry base to ten
# 2. related problem -> bit-math-matrix/must/multiply-strings.py
