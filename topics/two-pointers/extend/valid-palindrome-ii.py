# problem:
# LC 680 Valid Palindrome II (Easy)
# can the string become a palindrome after deleting at most one character?

# clarify:
# already a palindrome -> true, the deletion is optional
# empty or one char -> true
# case / punctuation -> compared as is (LC: lowercase letters only)

# design:
# two pointers, one skip
# at the first mismatch try skipping left or right


# is s[left..right] a palindrome as it is, no chars skipped
def is_pal_range(s, left, right):
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True


# LC 680: delete at most one char; T: O(n), S: O(1)
# T: O(n), S: O(1)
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


def test(label, s, want):
    got = valid_palindrome_one_delete(s)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("delete-right", 'abbca', True)
    test("delete-left", 'acbba', True)
    test("already", 'aba', True)
    test("two-away", 'abc', False)


main()


# follow-up:
# 1. k deletions -> compute the longest palindromic subsequence
# 2. related problem -> two-pointers/must/valid-palindrome.py
