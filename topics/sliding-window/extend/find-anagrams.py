# problem:
# LC 438 Find All Anagrams in a String (Medium)
# return every start idx in s where a substring is an anagram of p

# clarify:
# charset -> lowercase only, 26 slots
# p longer than s -> empty result
# overlapping matches -> each is reported
# output order -> increasing idx

# design:
# fixed-size window of letter counts
# fixed window of letter counts


# LC 438: start idxs of the anagrams of p inside s; fixed window of len(p)
# T: O(26 * len(s)), S: O(1)
def find_anagrams(s, p):
    if len(p) > len(s):
        return []
    # need = letter counts of p; window = letter counts of the last len(p) chars
    need = [0] * 26
    window = [0] * 26
    for c in p:
        need[ord(c) - ord("a")] += 1
    out = []
    for i in range(len(s)):
        window[ord(s[i]) - ord("a")] += 1
        # drop the char that just left the window
        if i >= len(p):
            window[ord(s[i - len(p)]) - ord("a")] -= 1
        if window == need:
            out.append(i - len(p) + 1)
    return out


def test(label, s, p, want):
    got = find_anagrams(s, p)
    ok = got == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("two-matches", 'cbaebabacd', 'abc', [0, 6])
    test("overlapping", 'abab', 'ab', [0, 1, 2])
    test("count-differs", 'abba', 'aab', [])
    test("p-longer", 'ab', 'abc', [])


main()


# follow-up:
# 1. existence only -> stop at the first matching window
# 2. related problem -> arrays-hashing/must/group-anagrams.py
