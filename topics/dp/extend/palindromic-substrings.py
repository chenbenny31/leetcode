# problem:
# LC 647 Palindromic Substrings
# Count palindromic substrings by position

# clarify:
# overlapping occurrences -> count separately

# design:
# expand around each character and gap, counting every matching pair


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


def test(label, s, want):
    ok = count_substrings(s) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("repeated", 'aaa', 6)
    test("distinct", 'ab', 2)


main()


# follow-up:
# 1. longest -> save the widest expansion
# 2. related problem -> dp/must/longest-palindromic-substring.py
