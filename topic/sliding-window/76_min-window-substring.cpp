// LC 76 Minimum Window Substring (Hard) — variable window, need counts + missing
// return the shortest substring of s holding every char of t with multiplicity, else ""
//
// clarify:
// charset -> ASCII, case-sensitive, 128 slots
// dup chars in t -> the window needs as many copies
// several shortest windows -> return the leftmost
// t empty -> assume non-empty

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: grow right until the window covers t, then drop surplus chars on the left
// T: O(|s| + |t|), S: O(1) — 128 slots
string minWindow(const string& s, const string& t) {
    // need[c] = copies of c the window still lacks (negative = extra copies)
    vector<int> need(128, 0);
    for (char c : t) {
        need[c]++;
    }
    // chars of t the window still lacks; 0 = window covers t
    int missing = t.size();
    int bestStart = 0;
    int bestLen = -1;
    int left = 0;
    int n = s.size();
    for (int right = 0; right < n; right++) {
        char c = s[right];
        if (need[c] > 0) {
            missing--;
        }
        need[c]--;
        if (missing > 0) { continue; }
        // drop left chars the window has more of than t needs
        while (need[s[left]] < 0) {
            need[s[left]]++;
            left++;
        }
        int len = right - left + 1;
        if (bestLen == -1 || len < bestLen) {
            bestLen = len;
            bestStart = left;
        }
    }
    if (bestLen == -1) {
        return "";
    }
    return s.substr(bestStart, bestLen);
}

void test(const string& label, const string& s, const string& t, const string& want) {
    cout << label << (minWindow(s, t) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("multiplicity", "abba", "aa", "abba");
    test("shorter-later", "xaybxab", "ab", "ab");
    test("whole", "cab", "abc", "cab");
    test("missing", "abc", "d", "");
    return 0;
}

// follow-up:
// 1. why O(n) -> right and left each move at most |s| times
