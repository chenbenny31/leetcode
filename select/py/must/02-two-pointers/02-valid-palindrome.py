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


# ==================== follow-up 1 ====================
# at most one deletion (LC 680) -> at the first mismatch try skipping i or j

# is s[i..j] a palindrome as it is, no chars skipped
def is_pal_range(s, i, j):
    while i < j:
        if s[i] != s[j]:
            return False
        i += 1
        j -= 1
    return True


# LC 680: delete at most one char; T: O(n), S: O(1)
def valid_palindrome_one_delete(s):
    i = 0
    j = len(s) - 1
    while i < j:
        if s[i] != s[j]:
            # at the first mismatch one of the two chars has to go
            return is_pal_range(s, i + 1, j) or is_pal_range(s, i, j - 1)
        i += 1
        j -= 1
    return True


# ==================== follow-up 3 ====================
# longest palindromic substring (LC 5) -> expand around each center

# LC 5: grow around each of the 2n - 1 centers; T: O(n^2), S: O(1)
def longest_palindrome(s):
    best_start = 0
    best_len = 0
    for center in range(len(s)):
        # odd len around center, even len around the gap after center
        for lo, hi in ((center, center), (center, center + 1)):
            while lo >= 0 and hi < len(s) and s[lo] == s[hi]:
                lo -= 1
                hi += 1
            # the loop went one step too far on each side
            if hi - lo - 1 > best_len:
                best_len = hi - lo - 1
                best_start = lo + 1
    return s[best_start:best_start + best_len]


# ==================== follow-up 4 ====================
# count palindromic substrings (LC 647) -> same centers, +1 per matching step

# 2n - 1 centers: an even one is a char, an odd one the gap after it
# T: O(n^2), S: O(1)
def count_palindromes(s):
    n = len(s)
    count = 0
    for center in range(2 * n - 1):
        lo = center // 2
        hi = lo + center % 2
        while lo >= 0 and hi < n and s[lo] == s[hi]:
            count += 1
            lo -= 1
            hi += 1
    return count


# ==================== tests ====================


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
# 4. count palindromic substrings (LC 647) -> same centers, +1 per matching step
# 5. at most k deletions (LC 1216) -> n - longest palindromic subsequence <= k
