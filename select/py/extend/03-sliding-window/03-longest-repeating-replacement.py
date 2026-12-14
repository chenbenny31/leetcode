# LC 424 Longest Repeating Character Replacement (Medium) — window, len - max_freq <= k
# change at most k letters of s; return len of longest substring of one repeated letter
#
# clarify:
# charset -> uppercase only, 26 slots
# k = 0 or k >= n -> ok, same code
# empty string -> 0
# return -> len, not the substring


# core idea: window valid while len - max_freq <= k (letters to change); else shrink left
# T: O(n), S: O(1)
def character_replacement(s, k):
    # count[c] = cnt of letter 'A' + c in window s[left..right]
    count = [0] * 26
    # max_freq = highest single-letter cnt any window has reached
    max_freq = 0
    best = 0
    left = 0
    for right in range(len(s)):
        letter = ord(s[right]) - ord("A")
        count[letter] += 1
        max_freq = max(max_freq, count[letter])
        # max_freq never decreased: only a larger max_freq can beat best
        while right - left + 1 - max_freq > k:
            count[ord(s[left]) - ord("A")] -= 1
            left += 1
        best = max(best, right - left + 1)
    return best


# ==================== follow-up 2 ====================
# binary array, flip at most k zeros (LC 1004) -> cnt zeros in window, shrink if > k

# T: O(n), S: O(1)
def longest_ones(nums, k):
    zeros = 0
    best = 0
    left = 0
    for right in range(len(nums)):
        if nums[right] == 0:
            zeros += 1
        while zeros > k:
            if nums[left] == 0:
                zeros -= 1
            left += 1
        best = max(best, right - left + 1)
    return best


# ==================== tests ====================


def test(label, s, k, want):
    ok = character_replacement(s, k) == want
    print(label, "PASS" if ok else "FAIL")


def main():
    test("no-change", "AABA", 0, 2)
    test("one-change", "ABAA", 1, 4)
    test("spread", "ABCAB", 2, 4)
    test("single", "B", 0, 1)


main()

# follow-up:
# 1. why stale max_freq is fine -> it only keeps an old valid len; best needs a larger one
# 2. binary array, flip at most k zeros (LC 1004) -> cnt zeros in window, shrink if > k
# 3. exact max_freq wanted -> max(count) over the 26 slots each step, O(26 n)
