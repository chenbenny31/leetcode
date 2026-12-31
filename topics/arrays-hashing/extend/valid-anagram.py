# problem:
# LC 242 Valid Anagram (Easy)
# return true if t uses exactly the same letters as s, each the same number of times

# clarify:
# charset -> lowercase only, 26 slots
# different len -> false
# both empty -> true
# Unicode -> hash map of code point -> count instead of 26 slots

# design:
# one count array, +1 for s and -1 for t
# equal len and every letter's balance ends at 0


# T: O(n), S: O(1)
def is_anagram(s, t):
    count = [0] * 26
    for ch in s:
        count[ord(ch) - ord("a")] += 1
    for ch in t:
        count[ord(ch) - ord("a")] -= 1
    return count == [0] * 26


def test(label, s, t, want):
    got = is_anagram(s, t)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("anagram", 'abca', 'caab', True)
    test("count-differs", 'aab', 'abb', False)
    test("len-differs", 'ab', 'abb', False)
    test("empty", '', '', True)


main()


# follow-up:
# 1. arbitrary characters -> use a frequency dict
# 2. group anagrams -> use a tuple of counts as key
