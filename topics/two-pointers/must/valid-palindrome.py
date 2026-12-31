# problem:
# LC 125 Valid Palindrome (Easy)
# after dropping every non-alphanumeric char and lowercasing, does s read the same
# forward and backward

# clarify:
# alphanumeric -> letters and digits; everything else is skipped
# case -> ignored
# empty or only symbols -> true

# design:
# two pointers from both ends
# move left and right inward, skip non-alphanumeric chars, compare lowercased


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


# ==================== follow-up 1 ====================
# standalone: two-pointers/extend/valid-palindrome-ii.py
# at most one deletion (LC 680) -> at the first mismatch try skipping left or right

# is s[left..right] a palindrome as it is, no chars skipped
def is_pal_range(s, left, right):
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True


# LC 680: delete at most one char; T: O(n), S: O(1)
def valid_palindrome_one_delete(s):
    left = 0
    right = len(s) - 1
    while left < right:
        if s[left] != s[right]:
            # at the first mismatch one of the two chars has to go
            return is_pal_range(s, left + 1, right) or is_pal_range(s, left, right - 1)
        left += 1
        right -= 1
    return True


# ==================== follow-up 3 ====================
# standalone: dp/must/longest-palindromic-substring.py
# longest palindromic substring (LC 5) -> expand around each center

# LC 5: grow around each of the 2n - 1 centers; T: O(n^2), S: O(1)
def longest_palindrome(s):
    best_start = 0
    best_len = 0
    for center in range(len(s)):
        # odd len around center, even len around the gap after center
        for left, right in ((center, center), (center, center + 1)):
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            # the loop went one step too far on each side
            if right - left - 1 > best_len:
                best_len = right - left - 1
                best_start = left + 1
    return s[best_start:best_start + best_len]


# ==================== follow-up 4 ====================
# standalone: dp/extend/palindromic-substrings.py
# count palindromic substrings (LC 647) -> same centers, +1 per matching step

# 2n - 1 centers: an even one is a char, an odd one the gap after it
# T: O(n^2), S: O(1)
def count_palindromes(s):
    n = len(s)
    count = 0
    for center in range(2 * n - 1):
        left = center // 2
        right = left + center % 2
        while left >= 0 and right < n and s[left] == s[right]:
            count += 1
            left -= 1
            right += 1
    return count


# follow-up:
# 2. no isalnum -> check "a" <= c <= "z", "A" <= c <= "Z", "0" <= c <= "9" by hand
# 5. at most k deletions (LC 1216) -> n - longest palindromic subsequence <= k
