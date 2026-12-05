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

# return substr -> keep start, len of best
# at most k distinct chars -> count dict, thrink while len(count) > k
# at most k replacement -> win-len - max-freq <= k
