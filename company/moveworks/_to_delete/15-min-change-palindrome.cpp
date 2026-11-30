// 15 · Lexicographically Smallest Palindrome + count (ServiceNow phone 2025-12, Easy)
// LC 2697 plus the count: return {min replacements that make s a palindrome, the
// lexicographically smallest palindrome reachable with that many replacements}
//
// clarify:
// only replacements -> no insert / delete
// odd len -> the middle char never changes
// chars -> lowercase letters; len >= 1

#include <iostream>
#include <string>
#include <utility>
#include <algorithm>
using std::cout;
using std::string;
using std::pair;
using std::min;

// core idea: each mismatched mirror pair costs exactly one change; set both to the
// smaller char, which is also the lexicographically smallest choice
// T: O(n), S: O(1) besides the copy of s
pair<int, string> makeSmallestPalindrome(string s) {
    int ops = 0;
    int i = 0;
    int j = (int)s.size() - 1;
    while (i < j) {
        if (s[i] != s[j]) {
            ops++;
            char c = min(s[i], s[j]);
            s[i] = c;
            s[j] = c;
        }
        i++;
        j--;
    }
    return {ops, s};
}

void test(const string& label, const string& s, int wantOps, const string& want) {
    pair<int, string> got = makeSmallestPalindrome(s);
    bool ok = got.first == wantOps && got.second == want;
    cout << label << (ok ? " PASS\n" : " FAIL\n");
}

int main() {
    test("one-char", "a", 0, "a");
    test("already-odd", "aba", 0, "aba");
    test("already-even", "abba", 0, "abba");
    test("one-pair", "ab", 1, "aa");
    test("right-is-smaller", "ba", 1, "aa");
    test("odd-middle-kept", "zbx", 1, "xbx");
    test("two-pairs", "abcd", 2, "abba");
}

// follow-up:
// 1. at most k changes, k > mismatches -> spend the rest outside-in making "aa" pairs
// 2. insertions instead (LC 1312) -> n - longest palindromic subsequence
// 3. palindrome after one deletion (LC 680) -> at the 1st mismatch try both skips
