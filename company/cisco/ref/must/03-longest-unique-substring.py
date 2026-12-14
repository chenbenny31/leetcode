# 03 · Longest Substring Without Repeats, Return It (Cisco embedded live, Medium)
# Adapted from select/py/must/03-sliding-window/01-longest-substring-no-repeat.py.
# Return the longest substring with distinct chars, using the earliest on ties.
#
# clarify:
# empty str -> ""
# spaces and symbols -> count like any other char


# core idea: jump the left edge past repeats and keep the winning start and len
# T: O(n), S: O(num of distinct chars), excluding the returned substring
def longest_unique_substring(text):
    # last[char] is the last idx where char appeared.
    last = {}
    left = 0
    best_start = 0
    best_len = 0
    for right, char in enumerate(text):
        if char in last and last[char] >= left:
            left = last[char] + 1
        last[char] = right
        length = right - left + 1
        if length > best_len:
            best_start = left
            best_len = length
    return text[best_start:best_start + best_len]


def test(label, text, want):
    print(label, "PASS" if longest_unique_substring(text) == want else "FAIL")


def main():
    test("first-of-ties", "abcabcbb", "abc")
    test("middle", "pwwkew", "wke")
    test("stale-idx", "abba", "ab")
    test("space-and-symbol", "a !", "a !")
    test("empty", "", "")


main()

# follow-up:
# 1. return only the length (LC 3) -> keep best_len
# 2. C version -> use a last-seen array for ASCII and return the start and len
# 3. at most k distinct -> use counts and shrink while there are more than k keys
