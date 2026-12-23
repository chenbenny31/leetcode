# problem:
# LC 151 Reverse Words in a String (Medium)
# reverse the word order of s, dropping extra spaces

# clarify:
# leading, trailing, repeated spaces -> dropped; one space between words
# empty or all spaces -> ""
# separator -> only ' '; every other char belongs to a word

# design:
# split and reverse
# split on whitespace and join words in reverse order


# T: O(n), S: O(n)
def reverse_words(s):
    words = s.split()
    words.reverse()
    return " ".join(words)


def test(label, s, want):
    got = reverse_words(s)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("three-words", 'red green blue', 'blue green red')
    test("extra-spaces", '  a   bc  ', 'bc a')
    test("one-word", 'hello', 'hello')


main()


# follow-up:
# 1. O(1) extra space, mutable str -> reverseWordsInPlace: reverse all, then each word
# 2. mutable input -> reverse all chars, reverse words, compact spaces
# 3. preserve spacing -> replace word slots from a stack
