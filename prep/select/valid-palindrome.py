"""
removing non-alpha-num, lowercase, return true if s is palindrome

clarify:
    alpha-num: letters and digits
    empty or single symbole -> True
"""

# two-pointers, skip non-alpha-num, compare with lower(), return False if early mis-match
# T: O(n), S: O(1)
def is_palindrome(s):
    left = 0
    right = len(s) - 1
    while left < right:
        if not s[left].isalnum():
            left += 1
            continue
        if not s[right].isalnum():
            right -= 1
            continue
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1
    return True

def test(label, s, want):
    ok = is_palindrome(s) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("empty", "", True)
    test("symbols-only", ".,", True)
    test("one-char", "a", True)
    test("case-ignored", "Aa", True)
    test("symbols-skipped", "a.b,a", True)
    test("not-palindrome", "ab", False)
    test("digits-count", "1a2", False)
    test("digit-vs-letter", "0P", False)

main()


def is_palin_range(s, left, right):
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True

# at most one del -> first mismatch skip 
def valid_palindrome_one_delete(s):
    left = 0
    right = len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return is_palin_range(s, left + 1, right) or is_palin_range(s, left, right - 1)
        left += 1
        right -= 1
    return True

# longest palindromic substr -> expand from each center, T: O(n^2), S: O(1)
def longest_palindrome(s):
    start = 0
    size = 0
    for center in range(len(s)):
        for lo, hi in ((center, center),
                       (center, center + 1)):
            while lo >= 0 and hi < len(s) and s[lo] == s[hi]:
                lo -= 1
                hi += 1
            if hi - lo - 1 > size:  # (lo, hi) is palin
                size = hi - lo - 1
                start = lo + 1
    return s[start : start + size]

# count palindromic substr
def count_palindromes(s):
    n = len(s)
    count = 0
    for center in range(len(s)):
        for lo, hi in ((center, center),
                       (center, center + 1)):
            while lo >= 0 and hi < n and s[lo] == s[hi]:
                count += 1
                lo -= 1
                hi += 1
    return count

