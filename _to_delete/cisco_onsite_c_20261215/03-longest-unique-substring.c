// LC 3 variant (Cisco embedded team, 2026-07): return the longest substring without
// repeating characters itself, the first one on ties. Characters are any byte.
#include <stdio.h>
#include <string.h>

// Sliding window [start, i]; jump start past the last copy of s[i] when it is inside
// the window. Returns the length and sets *best_start. T: O(n), S: O(1) (256 ints).
int longest_unique(const char *s, int *best_start) {
    // last[c] = last index where byte c was seen, -1 if never
    int last[256];
    for (int c = 0; c < 256; c++) {
        last[c] = -1;
    }
    int start = 0;
    int best_len = 0;
    *best_start = 0;
    for (int i = 0; s[i] != '\0'; i++) {
        unsigned char c = (unsigned char)s[i];
        // only move forward: an old copy before start is outside the window
        if (last[c] >= start) {
            start = last[c] + 1;
        }
        last[c] = i;
        if (i - start + 1 > best_len) {
            best_len = i - start + 1;
            *best_start = start;
        }
    }
    return best_len;
}

void test(const char *label, const char *s, const char *want) {
    int start = 0;
    int len = longest_unique(s, &start);
    int ok = len == (int)strlen(want) && strncmp(s + start, want, len) == 0;
    printf("%s %s\n", label, ok ? "PASS" : "FAIL");
}

int main(void) {
    test("basic", "abcabcbb", "abc");
    test("start-never-moves-back", "abba", "ab");
    test("empty", "", "");
    return 0;
}

// follow-up:
// 1. at most k repeats of each char -> count[c] and shrink while count[s[i]] > k
// 2. lowercase only -> last[26] indexed by c - 'a'
