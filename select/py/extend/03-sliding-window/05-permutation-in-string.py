# LC 567 Permutation in String (Medium) — fixed-size window of letter counts
# return True if some permutation of s1 is a substring of s2
#
# clarify:
# charset -> lowercase only, 26 slots
# s1 longer than s2 -> False
# empty s1 -> assume non-empty
# repeated letters -> cnts must match, not just the set


# core idea: slide window of size |s1| over s2; permutation iff letter cnts = s1's
# T: O(26 * n), S: O(1)
def check_inclusion(s1, s2):
    m = len(s1)
    # need[c] = cnt of letter 'a' + c in s1
    need = [0] * 26
    for c in s1:
        need[ord(c) - ord("a")] += 1
    # window[c] = cnt of letter 'a' + c in s2[i-m+1..i]
    window = [0] * 26
    for i in range(len(s2)):
        window[ord(s2[i]) - ord("a")] += 1
        # s2[i - m] just left the size-m window
        if i >= m:
            window[ord(s2[i - m]) - ord("a")] -= 1
        if window == need:
            return True
    return False


# ==================== follow-up 1 ====================
# all anagram starts (LC 438) -> same window; record i - m + 1 on every match

# starts in s2 of every anagram of s1. T: O(26 * n), S: O(1) besides the output
def find_anagrams(s2, s1):
    m = len(s1)
    need = [0] * 26
    for c in s1:
        need[ord(c) - ord("a")] += 1
    window = [0] * 26
    starts = []
    for i in range(len(s2)):
        window[ord(s2[i]) - ord("a")] += 1
        if i >= m:
            window[ord(s2[i - m]) - ord("a")] -= 1
        if window == need:
            starts.append(i - m + 1)
    return starts


# ==================== follow-up 2 ====================
# strict O(n) -> matches = letters whose two cnts agree; update only entering / leaving

# T: O(n + 26), S: O(1)
def check_inclusion_matches(s1, s2):
    m = len(s1)
    if m > len(s2):
        return False
    # diff[c] = cnt in window - cnt in s1; all 26 zero = permutation
    diff = [0] * 26
    for i in range(m):
        diff[ord(s1[i]) - ord("a")] -= 1
        diff[ord(s2[i]) - ord("a")] += 1
    matches = 0
    for c in range(26):
        if diff[c] == 0:
            matches += 1

    for i in range(m, len(s2)):
        if matches == 26:
            return True
        entering = ord(s2[i]) - ord("a")
        if diff[entering] == 0:
            matches -= 1
        diff[entering] += 1
        if diff[entering] == 0:
            matches += 1

        leaving = ord(s2[i - m]) - ord("a")
        if diff[leaving] == 0:
            matches -= 1
        diff[leaving] -= 1
        if diff[leaving] == 0:
            matches += 1
    return matches == 26


# ==================== tests ====================


def test(label, s1, s2, want):
    ok = check_inclusion(s1, s2) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("middle", "ab", "xbay", True)
    test("at-end", "abc", "xxcab", True)
    test("count-differs", "aab", "abba", False)
    test("too-long", "abc", "ab", False)


main()

# follow-up:
# 1. all anagram starts (LC 438) -> same window; record i - m + 1 on every match
# 2. strict O(n) -> matches = letters whose two cnts agree; update only entering / leaving
# 3. any charset -> need and window become dicts; delete a key when its cnt drops to 0
