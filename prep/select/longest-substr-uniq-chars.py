"""
return the len of longest substr with no repeat chars

clarify:
    chars -> any
    empty s -> 0
"""

def length_of_longest_substring(s):
    n = len(s)
    last = {}  # last[c] = lastest idx of c
    left = 0
    best = 0
    for right in range(n):
        c = s[right]
        if c in last and last[c] >= left:  # c is a dup char && c already in win
            left = last[c] + 1
        last[c] = right
        best = max(best, right - left + 1)
    return best

def test(label, s, want):
    ok = length_of_longest_substring(s) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("empty", "", 0)
    test("one", "a", 1)
    test("all-same", "aaa", 1)
    test("all-different", "abc", 3)
    test("repeat-later", "abca", 3)
    test("stale-idx", "abba", 2)
    test("space-counts", "a b", 3)

main()

# at most k distinct char, count dict, shrink while len(count) > k
def longest_k_distinct(s, k):
    freq = {}  # count of c inside win
    left = 0
    best = 0
    for right in range(len(s)):
        freq[s[right]] = freq.get(s[right], 0) + 1
        while len(freq) > k:
            freq[s[left]] -= 1
            if freq[s[left]] == 0:
                del freq[s[left]]
            left += 1
        best = max(best, right - left + 1)
    return best

# at most k replace to make identical, win-len - max-freq <= k
def character_replacement(s, k):
    freq = {}  # compose of win, ch:cnt
    left = 0
    max_freq = 0  # stale increasing
    for right in range(len(s)):
        freq[s[right]] = freq.get(s[right], 0) + 1
        max_freq = max(max_freq, count[s[right]])
        if right - left + 1 - max_freq > k:
            freq[s[left]] -= 1
            left += 1
        best = max(best, right - left + 1)
    return best

