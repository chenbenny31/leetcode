# problem:
# LC 214 Shortest Palindrome
# Prepend the fewest characters to make a palindrome

# clarify:
# allowed edits -> prepend only

# design:
# fail of s + '#' + rev(s); last = palindrome prefix


def build_fail(pattern):
    m = len(pattern)
    fail = [0] * m
    matched = 0
    for i in range(1, m):
        while matched > 0 and pattern[i] != pattern[matched]:
            matched = fail[matched - 1]
        if pattern[i] == pattern[matched]:
            matched += 1
        fail[i] = matched
    return fail


# prepend the fewest chars that make s a palindrome
# T: O(n), S: O(n)
def shortest_palindrome(s):
    joined = s + "#" + s[::-1]
    fail = build_fail(joined)
    keep = fail[len(joined) - 1]
    # the part after the palindromic prefix, mirrored in front
    tail = s[keep:]
    return tail[::-1] + s


def test(label, s, want):
    ok = shortest_palindrome(s) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("prepend", 'abb', 'bbabb')
    test("palindrome", 'aba', 'aba')


main()


# follow-up:
# 1. append instead -> find longest palindromic suffix
# 2. related problem -> arrays-hashing/must/find-first-occurrence.py
