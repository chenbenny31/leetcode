# 26 · LC 3 Longest Substring Without Repeating Characters (Medium) — window + last idx
# Adapted from select/py/must/03-sliding-window/01-longest-substring-no-repeat.py
# ByteDance evidence: compute SRE 2026-12 (xhs [35])
# return the len of the longest substring of s with no repeated char
#
# clarify:
# chars -> any (letters, digits, spaces, symbols)
# empty s -> 0


# core idea: if s[right] already appeared in the window,
# move the left edge just past its last idx
# T: O(n), S: O(alphabet)
def length_of_longest_substring(s):
    # last[c] = last idx where c was seen
    last = {}
    left = 0
    best = 0
    for right in range(len(s)):
        c = s[right]
        # an idx left of the window is stale and does not count
        if c in last and last[c] >= left:
            left = last[c] + 1
        last[c] = right
        best = max(best, right - left + 1)
    return best


# ==================== tests ====================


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


# ==================== follow-up 2 ====================
# at most k distinct chars (LC 340) -> count dict, shrink while len(count) > k

# LC 340: T: O(n), S: O(k)
def longest_k_distinct(s, k):
    # count[c] = times c is inside the window
    count = {}
    left = 0
    best = 0
    for right in range(len(s)):
        count[s[right]] = count.get(s[right], 0) + 1
        while len(count) > k:
            count[s[left]] -= 1
            if count[s[left]] == 0:
                del count[s[left]]
            left += 1
        best = max(best, right - left + 1)
    return best


# ==================== follow-up 3 ====================
# at most k replacements (LC 424) -> window len - max freq <= k

# LC 424: the longest window that becomes one letter after at most k replacements
# T: O(n), S: O(alphabet)
def character_replacement(s, k):
    count = {}
    left = 0
    # highest count of one letter in any window so far; it never has to go down,
    # because only a higher max_freq can give a longer answer
    max_freq = 0
    best = 0
    for right in range(len(s)):
        count[s[right]] = count.get(s[right], 0) + 1
        max_freq = max(max_freq, count[s[right]])
        # chars to replace = window len - max_freq; too many -> slide, don't grow
        if right - left + 1 - max_freq > k:
            count[s[left]] -= 1
            left += 1
        best = max(best, right - left + 1)
    return best

# follow-up:
# 1. return the substring -> keep best_start; answer s[best_start:best_start + best]
# 4. exactly k distinct (LC 992) -> atMost(k) - atMost(k - 1), add window len each step
# 5. min window covering t (LC 76) -> cpp/optional/03-sliding-window/02
