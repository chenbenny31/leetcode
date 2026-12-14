# LC 43 Multiply Strings (Medium) — big-number arithmetic on digit strs
# multiply two non-negative ints given as decimal strs; return the product as a str;
# no converting the inputs to a built-in int
#
# clarify:
# non-negative, digits only, no leading zeros (except "0") -> no sign handling
# len up to 200 -> no 64-bit shortcut
# zero operand -> return "0", not "000"
# negative inputs? -> follow-up


# digit list (most significant first) -> str without leading zeros
def to_str(digits):
    # keep the last digit so a zero is "0"
    start = 0
    while start < len(digits) - 1 and digits[start] == 0:
        start += 1
    chars = []
    for pos in range(start, len(digits)):
        chars.append(chr(ord("0") + digits[pos]))
    return "".join(chars)


# core idea: schoolbook: a[i] * b[j] lands at pos i + j + 1 of m + n digits; add all
# products first, then one carry pass from the right, strip the leading zeros
# T: O(m * n), S: O(m + n)
def multiply(a, b):
    m = len(a)
    n = len(b)
    # digits[pos] = sum of products for that pos, most significant first
    digits = [0] * (m + n)
    for i in range(m):
        for j in range(n):
            digits[i + j + 1] += (ord(a[i]) - ord("0")) * (ord(b[j]) - ord("0"))
    for pos in range(m + n - 1, 0, -1):
        digits[pos - 1] += digits[pos] // 10
        digits[pos] %= 10
    return to_str(digits)


# ==================== follow-up 1 ====================
# add strs (LC 415) / add binary (LC 67) -> two ptrs from the right with carry

# base 10 for LC 415, base 2 for LC 67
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


# ==================== follow-up 2 ====================
# subtract strs (Google) -> swap so the larger is on top; borrow, strip zeros

# no leading zeros in the inputs, so the longer str is the larger
def is_smaller(a, b):
    if len(a) != len(b):
        return len(a) < len(b)
    return a < b


def subtract_strings(a, b):
    sign = ""
    if is_smaller(a, b):
        a, b = b, a
        sign = "-"
    j = len(b) - 1
    borrow = 0
    digits = [0] * len(a)
    for i in range(len(a) - 1, -1, -1):
        diff = ord(a[i]) - ord("0") - borrow
        if j >= 0:
            diff -= ord(b[j]) - ord("0")
            j -= 1
        borrow = 0
        if diff < 0:
            diff += 10
            borrow = 1
        digits[i] = diff
    return sign + to_str(digits)


# ==================== follow-up 3 ====================
# plus one (LC 66) -> from the right: 9 -> 0 and carry on; else digit + 1 and stop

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


# ==================== follow-up 5 ====================
# lists in forward order (LC 445) -> two stacks, build the result from the back

class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


def add_forward(l1, l2):
    first = []
    while l1:
        first.append(l1.val)
        l1 = l1.next
    second = []
    while l2:
        second.append(l2.val)
        l2 = l2.next
    head = None
    carry = 0
    while first or second or carry:
        total = carry
        if first:
            total += first.pop()
        if second:
            total += second.pop()
        carry = total // 10
        head = ListNode(total % 10, head)
    return head


# ==================== follow-up 6 ====================
# negative inputs -> strip the signs, multiply, add '-' if exactly one is negative

def multiply_signed(a, b):
    negative = False
    if a.startswith("-"):
        a = a[1:]
        negative = not negative
    if b.startswith("-"):
        b = b[1:]
        negative = not negative
    product = multiply(a, b)
    # no "-0"
    if negative and product != "0":
        return "-" + product
    return product


# ==================== follow-up 7 ====================
# factorial of a large n -> digit list, least significant first, multiply by 2..n

def factorial_str(n):
    digits = [1]
    for factor in range(2, n + 1):
        carry = 0
        for i in range(len(digits)):
            total = digits[i] * factor + carry
            digits[i] = total % 10
            carry = total // 10
        while carry:
            digits.append(carry % 10)
            carry //= 10
    digits.reverse()
    return to_str(digits)


# ==================== follow-up 8 ====================
# big num / small int -> left to right: rest = rest * 10 + digit, emit rest // d

# d > 0; returns (quotient str, remainder)
def divide_small(a, d):
    digits = []
    rest = 0
    for ch in a:
        rest = rest * 10 + ord(ch) - ord("0")
        digits.append(rest // d)
        rest %= d
    return to_str(digits), rest


# ==================== tests ====================


def test(label, a, b, want):
    ok = multiply(a, b) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("carries", "99", "99", "9801")
    test("different-lengths", "12", "345", "4140")
    test("zero-operand", "0", "345", "0")
    test("beyond-64-bit", "10000000000", "10000000000", "100000000000000000000")


main()

# follow-up:
# 1. add strs (LC 415) / add binary (LC 67) -> two ptrs from the right with carry
# 2. subtract strs (Google) -> swap so the larger is on top; borrow, strip zeros
# 3. plus one (LC 66) -> from the right: 9 -> 0 and carry on; else digit + 1 and stop
# 4. add two nums as linked lists (LC 2) -> dummy head + carry: 02-merge-two-lists
# 5. lists in forward order (LC 445) -> two stacks, build the result from the back
# 6. negative inputs -> strip the signs, multiply, add '-' if exactly one is negative
# 7. factorial of a large n -> digit list, least significant first, multiply by 2..n
# 8. big num / small int -> left to right: rest = rest * 10 + digit, emit rest // d
