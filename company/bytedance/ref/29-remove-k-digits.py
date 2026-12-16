# 29 · Remove K Digits (LC 402, Medium) — Greedy stack
# Adapted from select/py/extend/05-stack/07-remove-k-digits.py
# remove k digits from num string to get the smallest number; no leading zeros
#
# clarify:
# k range -> k <= len of num
# leading zeros -> none in num; strip them from the result
# nothing left (k = len) -> "0"
# num size -> too long for an integer, stay on the string


# core idea: a bigger digit before a smaller one costs most -> pop it while k lasts;
# removals still left come off the end
# T: O(n), S: O(n)
def remove_k_digits(num, k):
    # kept digits, non-decreasing while removals remain
    stk = []
    for c in num:
        while k > 0 and stk and stk[-1] > c:
            stk.pop()
            k -= 1
        stk.append(c)
    # still non-decreasing: the largest digits sit at the end
    while k > 0 and stk:
        stk.pop()
        k -= 1
    start = 0
    while start < len(stk) and stk[start] == "0":
        start += 1
    result = "".join(stk[start:])
    if result == "":
        return "0"
    return result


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

# follow-up:
# 1. Explain why equal digits must stay and when to trim the tail.
