# 29 · Remove K Digits (LC 402, Medium) — Greedy stack
# Adapted from select/py/extend/05-stack/07-remove-k-digits.py
# remove k digits from num string to get the smallest number; no leading zeros
#
# clarify:
# k range -> k <= len of num
# leading zeros -> none in num; strip them from the result
# nothing left (k = len) -> "0"
# num size -> too long for an integer, stay on the string


# T: O(n), S: O(n)
# core idea: pop larger digits first, then trim the tail if needed.
def remove_k_digits(num, k):
    # 1. Spend removals where a smaller digit can move left.
    stk = []
    for digit in num:
        # Equal digits give no improvement. Save the removal for a later drop.
        while k > 0 and stk and stk[-1] > digit:
            stk.pop()
            k -= 1
        stk.append(digit)

    # 2. If removals remain, the digits are sorted. Trim the tail.
    for _ in range(k):
        stk.pop()

    # 3. Strip leading zeros only after all k removals.
    first_nonzero = 0
    while first_nonzero < len(stk) and stk[first_nonzero] == "0":
        first_nonzero += 1
    if first_nonzero == len(stk):
        return "0"

    result = []
    for i in range(first_nonzero, len(stk)):
        result.append(stk[i])
    return "".join(result)


# ==================== tests ====================


def test(label, num, k, want):
    ok = remove_k_digits(num, k) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("equal-before-drop", "112", 1, "11")
    test("drop-peaks", "1532", 2, "12")
    test("leading-zeros", "3045", 1, "45")
    test("increasing", "1234", 2, "12")
    test("remove-all", "52", 2, "0")


main()
