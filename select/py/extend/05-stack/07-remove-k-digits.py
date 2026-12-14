# LC 402 Remove K Digits (Medium) — monotonic increasing stack, greedy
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
    # kept digits, non-decreasing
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


# ==================== follow-up 1 ====================
# largest number instead -> mirror: pop while top < digit, then cut leftover k

# T: O(n), S: O(n)
def remove_k_digits_largest(num, k):
    # kept digits, non-increasing
    stk = []
    for c in num:
        while k > 0 and stk and stk[-1] < c:
            stk.pop()
            k -= 1
        stk.append(c)
    while k > 0 and stk:
        stk.pop()
        k -= 1
    if not stk:
        return "0"
    return "".join(stk)


# ==================== follow-up 2 ====================
# remove dup letters, smallest result (LC 316) -> same stack + last pos + in_stack

# pop a bigger letter only if it shows up again later. T: O(n), S: O(1), 26 letters
def remove_duplicate_letters(s):
    # last_pos[c] = last position of c in s
    last_pos = {}
    for i in range(len(s)):
        last_pos[s[i]] = i
    stk = []
    in_stack = set()
    for i in range(len(s)):
        c = s[i]
        if c in in_stack:
            continue
        while stk and stk[-1] > c and last_pos[stk[-1]] > i:
            in_stack.remove(stk.pop())
        stk.append(c)
        in_stack.add(c)
    return "".join(stk)


# ==================== tests ====================


def test(label, num, k, want):
    ok = remove_k_digits(num, k) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("drop-peaks", "1532", 2, "12")
    test("leading-zeros", "3045", 1, "45")
    test("increasing", "1234", 2, "12")
    test("remove-all", "52", 2, "0")


main()

# follow-up:
# 1. largest number instead -> mirror: pop while top < digit, then cut leftover k
# 2. remove dup letters, smallest result (LC 316) -> same stack + last pos + in_stack
# 3. smallest subsequence of len m (LC 1673) -> same stack with k = n - m removals
# 4. largest number from two arrays (LC 321) -> per split: best i + m - i digits, merge
