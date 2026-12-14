# LC 5 Longest Palindromic Substring (Medium) — expand around center
# return the longest substring of s that reads the same both ways (any one if tied)
#
# clarify:
# substring -> contiguous
# tie -> any one
# case-sensitive -> compare chars as is
# len of s -> >= 1, ~1000 so O(n^2) is fine


# grow s[left..right] outward while it stays a palindrome; returns the final len
def expand(s, left, right):
    n = len(s)
    while left >= 0 and right < n and s[left] == s[right]:
        left -= 1
        right += 1
    # the palindrome is s[left + 1..right - 1]
    return right - left - 1


# core idea: try all 2n - 1 centers: each char (odd) and each gap (even)
# T: O(n^2), S: O(1) besides the output
def longest_palindrome(s):
    # best palindrome = s[start, start + best)
    start = 0
    best = 0
    for i in range(len(s)):
        length = max(expand(s, i, i), expand(s, i, i + 1))
        if length > best:
            best = length
            # works for both: odd centers on i, even on the gap after i
            start = i - (length - 1) // 2
    return s[start:start + best]


# ==================== follow-up 1 ====================
# count palindromic substrings (LC 647) -> same centers, +1 per successful expand step


# T: O(n^2), S: O(1)
def count_substrings(s):
    n = len(s)
    total = 0
    # center c covers pos c // 2 and (c + 1) // 2
    for center in range(2 * n - 1):
        left = center // 2
        right = (center + 1) // 2
        while left >= 0 and right < n and s[left] == s[right]:
            total += 1
            left -= 1
            right += 1
    return total


# ==================== tests ====================


def test(label, s, want):
    ok = longest_palindrome(s) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("odd", "cabad", "aba")
    test("even", "xabbay", "abba")
    test("all-same", "aaaa", "aaaa")
    test("single", "z", "z")


main()

# follow-up:
# 1. count palindromic substrings (LC 647) -> same centers, +1 per successful expand step
# 2. O(n) -> Manacher: reuse the mirror's radius inside the rightmost palindrome
# 3. a later step reads many ranges -> pal[i][j] table (12-backtracking/06)
# 4. palindromic subsequence, not substring (LC 516) -> LCS of s and reversed s
