"""
return the longest substr with uniq chars, on tie: first one

clarify:
    empty str -> ""
    space/cymbols -> count too
"""

# jump the left edge, past repeats and bookkeep the window start and len
# T: O(n), S: O(n)
def longest_unique_substring(s):
    last = {}  # last[char] = latest idx of char
    left = 0
    start = 0
    size = 0
    for right in range(len(s)):
        c = s[right]
        if c in last and last[c] >= left:
            left = last[c] + 1
        last[c] = right

        if right - left + 1 > size:
            start = left
            size = right - left + 1
    return s[start : start + size]

def test(label, text, want):
    print(label, "PASS" if longest_unique_substring(text) == want else "FAIL")


def main():
    test("first-of-ties", "abcabcbb", "abc")
    test("middle", "pwwkew", "wke")
    test("stale-idx", "abba", "ab")
    test("space-and-symbol", "a !", "a !")
    test("empty", "", "")


main()

# at most k distinct: use counts + shrink when move than k keys
