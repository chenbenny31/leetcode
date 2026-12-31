# problem:
# LC 66 Plus One
# Add one to a list of decimal digits, most significant first

# clarify:
# carry past first digit -> prepend 1

# design:
# from the right: 9 -> 0 and carry on; else digit + 1 and stop


# T: O(n), S: O(n)
def plus_one(digits):
    out = digits[:]
    for i in range(len(out) - 1, -1, -1):
        if out[i] < 9:
            out[i] += 1
            return out
        out[i] = 0
    # all nines: one more digit
    out.insert(0, 1)
    return out


def test(label, digits, want):
    ok = plus_one(digits) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("carry", [9, 9], [1, 0, 0])
    test("zero", [0], [1])


main()


# follow-up:
# 1. plus k -> carry the remaining k through each digit
# 2. related problem -> bit-math-matrix/must/multiply-strings.py
