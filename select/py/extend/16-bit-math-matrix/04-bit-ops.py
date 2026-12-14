# Apple Bit Operations (Easy) — bit masks, val & (val - 1)
# (1) apply op "flip" or "clear" to bit i (from the LSB) of unsigned val, return it
# (2) cnt the set bits of a 32-bit unsigned value without strings or builtins
#
# clarify:
# i range -> assume 0..31
# unknown op -> return val unchanged
# value width -> 32 bits (C++: uint32_t)
# more ops (set / test)? -> follow-up

MOD = 1_000_000_007


# ==================== (1) ====================
# flip / clear bit i

# core idea: a mask with only bit i set; flip = XOR mask, clear = AND ~mask
# T: O(1), S: O(1)
def apply_op(val, i, op):
    # C++: 1u << i
    mask = 1 << i
    if op == "flip":
        return val ^ mask
    elif op == "clear":
        return val & ~mask
    return val


# ==================== (2) ====================
# cnt set bits

# core idea: val & (val - 1) drops the lowest set bit, so the loop runs once per set bit
# T: O(set bits), S: O(1)
def count_bits(val):
    cnt = 0
    while val != 0:
        val &= val - 1
        cnt += 1
    return cnt


# ==================== follow-up 1 ====================
# more ops -> set: OR with the mask; test: (val >> i) & 1

def set_bit(val, i):
    return val | (1 << i)


def test_bit(val, i):
    return (val >> i) & 1


# ==================== follow-up 3 ====================
# cnt without the trick -> test each of the 32 bits with shift + AND, O(32)

def count_bits_scan(val):
    cnt = 0
    for i in range(32):
        cnt += (val >> i) & 1
    return cnt


# ==================== follow-up 5 ====================
# good numbers (LC 1922) -> 5^ceil(n/2) * 4^floor(n/2) mod 1e9+7, fast modular pow

# C++: long long, the products reach about 1e18
def mod_pow(base, exponent):
    result = 1
    while exponent > 0:
        if exponent % 2 == 1:
            result = result * base % MOD
        base = base * base % MOD
        exponent //= 2
    return result


def count_good_numbers(n):
    return mod_pow(5, (n + 1) // 2) * mod_pow(4, n // 2) % MOD


# ==================== follow-up 6 ====================
# max k to sort a permutation (LC 3644) -> AND of the values with nums[i] != i; else 0

def sort_permutation(nums):
    # -1 = all ones, the neutral value of AND
    k = -1
    for i in range(len(nums)):
        if nums[i] != i:
            k &= nums[i]
    if k == -1:
        return 0
    return k


# ==================== follow-up 7 ====================
# power of two (LC 231) -> val > 0 and val & (val - 1) == 0; lowest bit: val & -val

def is_power_of_two(val):
    return val > 0 and val & (val - 1) == 0


def lowest_set_bit(val):
    return val & -val


# ==================== tests ====================


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    test("flip", apply_op(0b1010, 1, "flip"), 0b1000)
    test("clear", apply_op(0b1010, 3, "clear"), 0b0010)
    test("count", count_bits(0b10110000), 3)
    test("count-all-ones", count_bits(0xFFFFFFFF), 32)


main()

# follow-up:
# 1. more ops -> set: OR with the mask; test: (val >> i) & 1
# 2. why 1u, not 1 in C++ -> signed 1 << 31 lands on the sign bit of an int
# 3. cnt without the trick -> test each of the 32 bits with shift + AND, O(32)
# 4. pow(x, n) (LC 50) -> 10-pow-x-n
# 5. good numbers (LC 1922) -> 5^ceil(n/2) * 4^floor(n/2) mod 1e9+7, fast modular pow
# 6. max k to sort a permutation (LC 3644) -> AND of the values with nums[i] != i; else 0
# 7. power of two (LC 231) -> val > 0 and val & (val - 1) == 0; lowest bit: val & -val
