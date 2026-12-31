# problem:
# LC 1922 Count Good Numbers
# Count digit strings with even digits at even indices and primes at odd indices

# clarify:
# indices -> zero-based, leading zero allowed

# design:
# 5^ceil(n/2) * 4^floor(n/2) mod 1e9+7, fast modular pow


MOD = 1_000_000_007


# C++: long long, the products reach about 1e18
def mod_pow(base, exponent):
    result = 1
    while exponent > 0:
        if exponent % 2 == 1:
            result = result * base % MOD
        base = base * base % MOD
        exponent //= 2
    return result


# T: O(log(n+1)), S: O(1)
def count_good_numbers(n):
    return mod_pow(5, (n + 1) // 2) * mod_pow(4, n // 2) % MOD


def test(label, n, want):
    ok = count_good_numbers(n) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("one", 1, 5)
    test("two", 2, 20)


main()


# follow-up:
# 1. longer periods -> exponentiate one full period
# 2. related problem -> bit-math-matrix/must/bit-ops.py
