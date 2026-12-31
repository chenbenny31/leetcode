# problem:
# LC 372 Super Pow
# Compute a raised to a decimal digit sequence modulo 1337

# clarify:
# digits -> most significant first

# design:
# per digit: res = res^10 * a^digit % 1337


def mod_pow(base, exponent, mod):
    result = 1 % mod
    base %= mod
    while exponent > 0:
        if exponent % 2 == 1:
            result = result * base % mod
        base = base * base % mod
        exponent //= 2
    return result


# T: O(n), S: O(1)
def super_pow(a, digits):
    res = 1
    for digit in digits:
        res = mod_pow(res, 10, 1337) * mod_pow(a, digit, 1337) % 1337
    return res


def test(label, a, digits, want):
    ok = super_pow(a, digits) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("two-digits", 2, [1, 0], 1024)
    test("single", 3, [2], 9)


main()


# follow-up:
# 1. other radix -> raise prior result to the radix
# 2. related problem -> bit-math-matrix/must/pow-x-n.py
