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

# at most one del -> first mis-match skip left or right
