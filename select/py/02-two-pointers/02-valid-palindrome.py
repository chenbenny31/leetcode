# LC 125 Valid Palindrome (Easy) — two pointers from both ends
# after dropping every non-alphanumeric char and lowercasing, does s read the same
# forward and backward
#
# clarify:
# alphanumeric -> letters and digits; everything else is skipped
# case -> ignored
# empty or only symbols -> true


# core idea: move i and j inward, skip non-alphanumeric chars, compare lowercased
# T: O(n), S: O(1)
def is_palindrome(s):
    i = 0
    j = len(s) - 1
    while i < j:
        if not s[i].isalnum():
            i += 1
            continue
        if not s[j].isalnum():
            j -= 1
            continue
        if s[i].lower() != s[j].lower():
            return False
        i += 1
        j -= 1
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

# follow-up:
# 1. at most one deletion (LC 680) -> at the first mismatch try skipping i or j
# 2. no isalnum -> check "a" <= c <= "z", "A" <= c <= "Z", "0" <= c <= "9" by hand
# 3. longest palindromic substring (LC 5) -> expand around each center
