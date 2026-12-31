# problem:
# LC 408 Valid Word Abbreviation (Easy)
# is abbr a valid abbreviation of word? Non-adjacent substrings are replaced by their
# length (no leading zeros, none empty)

# clarify:
# number starting with '0' ("0", "02") -> false
# digits in a row -> read as one number, so two replacements cannot be adjacent
# huge number -> false once it passes len(word), so no int overflow
# one string ends first -> false

# design:
# two pointers
# a letter must match, a number skips that many letters; both end together


# T: O(n + m), S: O(1)
def valid_word_abbreviation(word, abbr):
    i = 0
    j = 0
    while j < len(abbr):
        if abbr[j].isdigit():
            if abbr[j] == "0":
                return False
            skip = 0
            while j < len(abbr) and abbr[j].isdigit():
                skip = skip * 10 + int(abbr[j])
                if skip > len(word):
                    return False
                j += 1
            i += skip
        else:
            if i >= len(word) or word[i] != abbr[j]:
                return False
            i += 1
            j += 1
    return i == len(word)


def test(label, word, abbr, want):
    got = valid_word_abbreviation(word, abbr)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("letters-and-number", 'internal', 'i6l', True)
    test("number-only", 'word', '4', True)
    test("overshoot", 'word', 'w4d', False)
    test("leading-zero", 'word', 'w02d', False)
    test("wrong-letter", "cat", "c1r", False)
    test("too-far", "cat", "20", False)


main()


# follow-up:
# 1. wildcard -> consume one char for '?' without comparing
# 2. many queries -> group words by length before matching
