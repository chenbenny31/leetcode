# problem:
# LC 290 Word Pattern (Easy)
# s holds words split by single spaces; true if the letters of pattern and the words
# match one to one, in order

# clarify:
# charset -> lowercase letters and single spaces, no leading / trailing space
# two letters, same word -> false, the mapping is a bijection
# num of words != num of letters -> false

# design:
# each pair (letter, word) must agree with both maps


# T: O(len of s), S: O(len of s)
def word_pattern(pattern, s):
    words = s.split()
    if len(words) != len(pattern):
        return False
    forward = {}
    backward = {}
    for ch, word in zip(pattern, words):
        if ch in forward and forward[ch] != word:
            return False
        if word in backward and backward[word] != ch:
            return False
        forward[ch] = word
        backward[word] = ch
    return True


def test(label, pattern, s, want):
    got = word_pattern(pattern, s)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("match", 'abba', 'dog cat cat dog', True)
    test("letter-two-words", 'aa', 'dog cat', False)
    test("word-two-letters", 'ab', 'dog dog', False)
    test("len-differs", 'a', 'dog cat', False)


main()


# follow-up:
# 1. many-to-one mapping -> drop the reverse map
# 2. substring matches -> backtrack over unused word boundaries
