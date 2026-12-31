# problem:
# LC 459 Repeated Substring Pattern (Easy)
# can s be built by repeating one of its substrings two or more times?

# clarify:
# single char -> false
# all same char, len >= 2 -> true
# empty s -> assumed not to happen (len >= 1)

# design:
# find s inside s + s
# s inside (s + s) without first and last char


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


# T: O(n), S: O(n)
def repeated_pattern_doubled(s):
    doubled = s + s
    fail = build_fail(s)
    matched = 0
    for i in range(1, len(doubled) - 1):
        while matched and s[matched] != doubled[i]:
            matched = fail[matched - 1]
        if s[matched] == doubled[i]:
            matched += 1
        if matched == len(s):
            return True
    return False


def test(label, s, want):
    got = repeated_pattern_doubled(s)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("repeats", 'abcabcabc', True)
    test("no-repeat", 'abcab', False)
    test("single-char", 'a', False)
    test("same-chars", 'zzzz', True)


main()


# follow-up:
# 1. shortest period -> derive it from the final KMP prefix length
# 2. related problem -> arrays-hashing/must/find-first-occurrence.py
