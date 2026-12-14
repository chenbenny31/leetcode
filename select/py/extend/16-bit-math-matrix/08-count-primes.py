# LC 204 Count Primes (Medium) — trial division + sieve of Eratosthenes
# is_prime(n): is n prime; count_primes(n): num of primes strictly < n
#
# clarify:
# strictly below n or up to n -> strictly below (LC 204)
# 0 and 1 -> not prime
# how large is n -> the sieve needs O(n) memory
# one query or many -> many: sieve once, O(1) each


# ==================== (1) ====================
# is_prime: trial division

# core idea: a composite n has a divisor d with d * d <= n, so try 2..sqrt(n) only
# T: O(sqrt(n)), S: O(1)
def is_prime(n):
    if n < 2:
        return False
    # C++: long long i, i * i must not overflow
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


# ==================== (2) ====================
# count_primes: sieve of Eratosthenes

# core idea: an unmarked i is prime; mark its multiples from i * i on
# T: O(n log log n), S: O(n) (harmonic sum over primes)
def count_primes(n):
    if n < 3:
        return 0
    # composite[v] = v has a prime factor smaller than itself
    composite = [False] * n
    cnt = 0
    for i in range(2, n):
        if composite[i]:
            continue
        cnt += 1
        for multiple in range(i * i, n, i):
            composite[multiple] = True
    return cnt


# ==================== follow-up 1 ====================
# right-truncatable primes <= n -> sieve, good[i] = prime[i] and good[i // 10]

def sieve(n):
    # prime[v] for v in 0..n
    prime = [True] * (n + 1)
    for i in range(min(2, n + 1)):
        prime[i] = False
    i = 2
    while i * i <= n:
        if prime[i]:
            for multiple in range(i * i, n + 1, i):
                prime[multiple] = False
        i += 1
    return prime


# every prefix of the num is prime. T: O(n log log n), S: O(n)
def truncatable_primes(n):
    prime = sieve(n)
    good = [False] * (n + 1)
    out = []
    for i in range(2, n + 1):
        good[i] = prime[i] and (i < 10 or good[i // 10])
        if good[i]:
            out.append(i)
    return out


# ==================== follow-up 2 ====================
# the same for a huge n -> grow from 2, 3, 5, 7 by appending 1 / 3 / 7 / 9

def truncatable_primes_grow(n):
    out = []
    q = []
    for first in [2, 3, 5, 7]:
        if first <= n:
            q.append(first)
    pos = 0
    # q is read in order and only appended to
    while pos < len(q):
        cur = q[pos]
        pos += 1
        out.append(cur)
        for digit in [1, 3, 7, 9]:
            nxt = cur * 10 + digit
            if nxt <= n and is_prime(nxt):
                q.append(nxt)
    return out


# ==================== follow-up 3 ====================
# prime factorization -> divide out i from 2 while i * i <= n; leftover > 1: prime

# T: O(sqrt(n))
def factorize(n):
    factors = []
    i = 2
    while i * i <= n:
        while n % i == 0:
            factors.append(i)
            n //= i
        i += 1
    if n > 1:
        factors.append(n)
    return factors


# ==================== follow-up 4 ====================
# gcd / lcm -> Euclid: gcd(a, b) = gcd(b, a % b), gcd(a, 0) = a; lcm = a // gcd * b

# T: O(log min(a, b))
def gcd(a, b):
    while b != 0:
        rest = a % b
        a = b
        b = rest
    return a


def lcm(a, b):
    # divide first, so C++ does not overflow on the product
    return a // gcd(a, b) * b


# ==================== follow-up 6 ====================
# many queries below a limit -> sieve once; prefix cnt for "primes in [lo, hi]"

class PrimeRange:
    def __init__(self, limit):
        prime = sieve(limit)
        # prefix[v] = num of primes below v
        self.prefix = [0] * (limit + 2)
        for val in range(limit + 1):
            self.prefix[val + 1] = self.prefix[val] + prime[val]

    # 0 <= lo <= hi <= limit
    def count(self, lo, hi):
        return self.prefix[hi + 1] - self.prefix[lo]


# ==================== follow-up 7 ====================
# factorize many nums -> sieve the smallest prime factor, divide it out: O(log v)

class Factorizer:
    def __init__(self, limit):
        # spf[v] = smallest prime factor of v
        self.spf = [0] * (limit + 1)
        for i in range(2, limit + 1):
            if self.spf[i] != 0:
                continue
            for multiple in range(i, limit + 1, i):
                if self.spf[multiple] == 0:
                    self.spf[multiple] = i

    def factorize(self, val):
        factors = []
        while val > 1:
            p = self.spf[val]
            factors.append(p)
            val //= p
        return factors


# ==================== tests ====================


def test_prime(label, n, want):
    ok = is_prime(n) == want
    print(label, "PASS" if ok else "FAIL")


def test(label, n, want):
    by_division = 0
    for i in range(n):
        if is_prime(i):
            by_division += 1
    ok = count_primes(n) == want and by_division == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test_prime("zero", 0, False)
    test_prime("one", 1, False)
    test_prime("two", 2, True)
    test_prime("odd-square", 9, False)
    test_prime("large-prime", 97, True)
    test("below-two", 2, 0)
    test("below-three", 3, 1)
    test("below-twelve", 12, 5)


main()

# follow-up:
# 1. right-truncatable primes <= n -> sieve, good[i] = prime[i] and good[i // 10]
# 2. the same for a huge n -> grow from 2, 3, 5, 7 by appending 1 / 3 / 7 / 9
# 3. prime factorization -> divide out i from 2 while i * i <= n; leftover > 1: prime
# 4. gcd / lcm -> Euclid: gcd(a, b) = gcd(b, a % b), gcd(a, 0) = a; lcm = a // gcd * b
# 5. one query with n up to 1e12 -> trial division up to 1e6 is enough
# 6. many queries below a limit -> sieve once; prefix cnt for "primes in [lo, hi]"
# 7. factorize many nums -> sieve the smallest prime factor, divide it out: O(log v)
