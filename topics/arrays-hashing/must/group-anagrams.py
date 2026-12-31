# problem:
# LC 49 Group Anagrams (Medium)
# group the strs that are anagrams of each other; groups and strs in any order

# clarify:
# chars -> lowercase a-z
# empty strs -> they share the all-zero key
# output order -> any, so the test sorts both sides

# design:
# dict keyed by letter counts
# anagrams have the same 26 letter counts, so they share one tuple key


from collections import defaultdict


# T: O(W + L), S: O(W) — W = num of words, L = total num of chars
def group_anagrams(strs):
    # groups[key] holds every word with this letter-count tuple.
    groups = defaultdict(list)
    first_letter = ord("a")
    for word in strs:
        counts = [0] * 26
        for char in word:
            index = ord(char) - first_letter
            counts[index] += 1
        groups[tuple(counts)].append(word)
    return list(groups.values())


# groups and words come out in any order: print them and read


def test(label, strs, want):
    ok = sorted(group_anagrams(strs)) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("empty", [], [])
    test("anagrams", ['ab', 'ba'], [['ab', 'ba']])
    test("distinct", ['a', 'b'], [['a'], ['b']])
    test("counts", ['aab', 'abb'], [['aab'], ['abb']])
    test("duplicates", ['a', 'a'], [['a', 'a']])
    test("blanks", ['', ''], [['', '']])


main()


# ==================== follow-up 3 ====================
# standalone: sliding-window/extend/find-anagrams.py
# anagrams of p inside s (LC 438) -> fixed window of letter counts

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


# follow-up:
# 1. arbitrary charset -> use the sorted chars as the key
# 2. one pair only (LC 242) -> Counter(a) == Counter(b)
# 4. group shifted strs (LC 249) -> key = (s[i] - s[i - 1]) % 26; C++ adds 26
