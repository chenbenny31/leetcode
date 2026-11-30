# 13 · Min-Change Palindrome, Smallest (phone screen, Easy) — LC 2697 + the count
# return (min replacements to make s a palindrome, the lexicographically smallest
# palindrome reachable with that many replacements)
#
# clarify:
# only replacements -> yes, no insert / delete
# chars -> lowercase letters
# odd len -> the middle char never changes
# empty str -> not given (len >= 1)


# core idea: each mismatched mirror pair costs one change; set both to the smaller char
# T: O(n), S: O(n) — the list copy
def make_smallest_palindrome(s):
    # str is immutable, so edit a list of chars
    chars = list(s)
    ops = 0
    left = 0
    right = len(chars) - 1
    while left < right:
        if chars[left] != chars[right]:
            ops += 1
            c = min(chars[left], chars[right])
            chars[left] = c
            chars[right] = c
        left += 1
        right -= 1
    return ops, "".join(chars)


def test(label, s, want_ops, want):
    ops, result = make_smallest_palindrome(s)
    ok = ops == want_ops and result == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("one-char", "a", 0, "a")
    test("already-odd", "aba", 0, "aba")
    test("already-even", "abba", 0, "abba")
    test("one-pair", "ab", 1, "aa")
    test("right-is-smaller", "ba", 1, "aa")
    test("odd-middle-kept", "zbx", 1, "xbx")
    test("two-pairs", "abcd", 2, "abba")


main()

# follow-up:
# 1. at most k changes, k > mismatches -> spend the rest outside-in making "aa" pairs
# 2. insertions instead of replacements (LC 1312) -> n - longest palindromic subsequence
# 3. palindrome after one deletion (LC 680) -> on the 1st mismatch try both skips
