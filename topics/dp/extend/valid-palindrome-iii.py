# problem:
# LC 1216 Valid Palindrome III
# Can at most k deletions turn a string into a palindrome

# clarify:
# empty string -> valid

# design:
# interval DP minimizes deletions by dropping mismatched ends


# T: O(n^2), S: O(n)
def is_valid_palindrome(s, k):
    dp = [0] * len(s)
    for left in range(len(s) - 2, -1, -1):
        diag = 0
        for right in range(left + 1, len(s)):
            old = dp[right]
            if s[left] == s[right]:
                dp[right] = diag
            else:
                dp[right] = min(old, dp[right - 1]) + 1
            diag = old
    return not s or dp[-1] <= k


def test(label, s, k, want):
    ok = is_valid_palindrome(s, k) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("palindrome", 'abcba', 0, True)
    test("insufficient", 'abcd', 2, False)


main()


# follow-up:
# 1. recover deletions -> keep a full interval table
# 2. related problem -> two-pointers/must/valid-palindrome.py
