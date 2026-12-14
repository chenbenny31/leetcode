# LC 3 Longest Substring Without Repeating Characters (Medium) — window + last idx
# return the len of the longest substring of s with no repeated char
#
# clarify:
# chars -> any (letters, digits, spaces, symbols)
# empty s -> 0


# core idea: grow the window to the right; when s[r] was already seen inside the window,
# move the left edge just past its last idx
# T: O(n), S: O(alphabet)
def length_of_longest_substring(s):
    # last[c] = last idx where c was seen
    last = {}
    left = 0
    best = 0
    for r in range(len(s)):
        c = s[r]
        # an idx left of the window is stale and does not count
        if c in last and last[c] >= left:
            left = last[c] + 1
        last[c] = r
        best = max(best, r - left + 1)
    return best


# ==================== follow-up 2 ====================
# at most k distinct chars (LC 340) -> count dict, shrink while len(count) > k

# LC 340: T: O(n), S: O(k)
def longest_k_distinct(s, k):
    # count[c] = times c is inside the window
    count = {}
    left = 0
    best = 0
    for r in range(len(s)):
        count[s[r]] = count.get(s[r], 0) + 1
        while len(count) > k:
            count[s[left]] -= 1
            if count[s[left]] == 0:
                del count[s[left]]
            left += 1
        best = max(best, r - left + 1)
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
    for r in range(len(s)):
        count[s[r]] = count.get(s[r], 0) + 1
        max_freq = max(max_freq, count[s[r]])
        # chars to replace = window len - max_freq; too many -> slide, don't grow
        if r - left + 1 - max_freq > k:
            count[s[left]] -= 1
            left += 1
        best = max(best, r - left + 1)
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

# follow-up:
# 1. return the substring -> keep best_start; answer s[best_start:best_start + best]
# 2. at most k distinct chars (LC 340) -> count dict, shrink while len(count) > k
# 3. at most k replacements (LC 424) -> window len - max freq <= k
# 4. exactly k distinct (LC 992) -> atMost(k) - atMost(k - 1), atMost adds r - left + 1
# 5. min window covering t (LC 76) -> cpp/optional/03-sliding-window/02
