// LC 1044 Longest Duplicate Substring (Hard) — binary search on len + rolling hash
// return any longest substring of s that occurs at least twice (occurrences may
// overlap), or "" if there is none
//
// clarify:
// no repeated char -> return ""
// chars -> lowercase a-z
// overlapping occurrences -> counted, "aaaa" gives "aaa"
// hash collision -> matches are not verified; mod 2^61 - 1 makes one very unlikely

#include <iostream>
#include <string>
#include <unordered_map>

using std::cout;
using std::string;
using std::unordered_map;

const long long MOD = (1LL << 61) - 1;   // large prime keeps collisions negligible
const long long BASE = 131;

// a * b % MOD; __int128 holds the full product
// T: O(1), S: O(1)
long long mulmod(long long a, long long b) {
    return (__int128)a * b % MOD;
}

// Rabin-Karp: start of the first window of `len` whose hash was seen before, or -1
// T: O(n), S: O(n)
int dupStart(const string& s, int len) {
    int n = s.size();
    long long hash = 0;   // hash of the current window
    long long top = 1;    // BASE^len, the weight of the char leaving the window

    for (int i = 0; i < len; i++) {
        hash = (mulmod(hash, BASE) + (s[i] - 'a' + 1)) % MOD;
        top = mulmod(top, BASE);
    }

    unordered_map<long long, int> seen;   // window hash -> start of its first occurrence
    seen[hash] = 0;

    for (int i = len; i < n; i++) {
        hash = (mulmod(hash, BASE) + (s[i] - 'a' + 1)) % MOD;
        hash = (hash + MOD - mulmod(s[i - len] - 'a' + 1, top)) % MOD;
        int start = i - len + 1;
        if (seen.count(hash)) { return start; }
        seen[hash] = start;
    }

    return -1;
}

// core idea: a duplicate of len L implies one of len L - 1, so binary search the len
// T: O(n log n) expected, S: O(n)
string longestDupSubstring(string s) {
    int n = s.size();
    // lens in [lo, hi) are still untested; a full-len duplicate is impossible
    int lo = 1, hi = n;
    string best;

    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        int start = dupStart(s, mid);
        if (start != -1) {
            best = s.substr(start, mid);
            lo = mid + 1;
        } else {
            hi = mid;
        }
    }

    return best;
}

void test(const string& label, const string& s, const string& want) {
    cout << label << (longestDupSubstring(s) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("inner-repeat", "xabcyabc", "abc");
    test("all-distinct", "abcd", "");
    test("overlap", "aaaa", "aaa");
    test("single-char", "a", "");
}
