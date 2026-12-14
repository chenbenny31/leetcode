# LC 50 Pow(x, n) (Medium) — exponentiation by squaring
# return x^n for an integer n; n may be negative
#
# clarify:
# n = INT_MIN -> -n overflows a C++ int, use long long
# x = 0 with a negative n -> 1 / 0, assume not asked
# overflow to infinity -> let the float handle it
# precision -> compare within 1e-9

INT_MIN = -(2**31)


# core idea: read n in binary: square the base per bit, multiply into the result when the
# bit is set; negative n = (1 / x)^|n|
# T: O(log n), S: O(1)
def my_pow(x, n):
    # base = x^(2^bit) for the bit being read
    base = x
    exponent = n
    if exponent < 0:
        # invert first: an underflow to 0 at the end would make Python raise on 1 / 0
        base = 1.0 / base
        exponent = -exponent
    result = 1.0
    while exponent > 0:
        if exponent % 2 == 1:
            result *= base
        base *= base
        exponent //= 2
    return result


# ==================== follow-up 1 ====================
# modular pow, e.g. LC 1922 -> the same loop on ints with % mod after every multiply

# exponent >= 0. C++: long long for the products
def mod_pow(base, exponent, mod):
    result = 1 % mod
    base %= mod
    while exponent > 0:
        if exponent % 2 == 1:
            result = result * base % mod
        base = base * base % mod
        exponent //= 2
    return result


# ==================== follow-up 2 ====================
# n-th Fibonacci in O(log n) -> the same loop on the 2 x 2 matrix [[1, 1], [1, 0]]

def mat_mul(a, b):
    out = [[0, 0], [0, 0]]
    for i in range(2):
        for j in range(2):
            for k in range(2):
                out[i][j] += a[i][k] * b[k][j]
    return out


# fib(0) = 0, fib(1) = 1
def fib(n):
    base = [[1, 1], [1, 0]]
    result = [[1, 0], [0, 1]]
    while n > 0:
        if n % 2 == 1:
            result = mat_mul(result, base)
        base = mat_mul(base, base)
        n //= 2
    return result[0][1]


# ==================== follow-up 3 ====================
# exponent as a digit array (LC 372) -> per digit: res = res^10 * a^digit % 1337

def super_pow(a, digits):
    res = 1
    for digit in digits:
        res = mod_pow(res, 10, 1337) * mod_pow(a, digit, 1337) % 1337
    return res


# ==================== follow-up 4 ====================
# recursive form -> half = pow(x, n // 2); half * half, times x when n is odd

# n >= 0; the negative case is pow(1 / x, -n). T: O(log n), S: O(log n)
def pow_rec(x, n):
    if n == 0:
        return 1.0
    half = pow_rec(x, n // 2)
    if n % 2 == 1:
        return half * half * x
    return half * half


# ==================== follow-up 5 ====================
# integer square root (LC 69) -> binary search for the first r with r * r > val

# val >= 0. C++: long long for mid * mid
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


# ==================== tests ====================


def test(label, x, n, want):
    ok = abs(my_pow(x, n) - want) < 1e-9
    print(label, "PASS" if ok else "FAIL")


def main():
    test("odd-exponent", 3.0, 5, 243.0)
    test("negative-exponent", 2.0, -2, 0.25)
    test("zero-exponent", 7.0, 0, 1.0)
    test("int-min-exponent", -1.0, INT_MIN, 1.0)


main()

# follow-up:
# 1. modular pow, e.g. LC 1922 -> the same loop on ints with % mod after every multiply
# 2. n-th Fibonacci in O(log n) -> the same loop on the 2 x 2 matrix [[1, 1], [1, 0]]
# 3. exponent as a digit array (LC 372) -> per digit: res = res^10 * a^digit % 1337
# 4. recursive form -> half = pow(x, n // 2); half * half, times x when n is odd
# 5. integer square root (LC 69) -> binary search for the first r with r * r > val
