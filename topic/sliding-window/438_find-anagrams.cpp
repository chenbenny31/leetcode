// LC 438 Find All Anagrams in a String (Medium) — fixed-size window of letter counts
// return every start idx in s where a substring is an anagram of p
//
// clarify:
// charset -> lowercase only, 26 slots
// p longer than s -> empty result
// overlapping matches -> each is reported
// output order -> increasing idx

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: slide a window of size |p| over s; anagram iff letter cnts equal p's
// T: O(26 * n), S: O(1) — besides the output
vector<int> findAnagrams(const string& s, const string& p) {
    int n = s.size();
    int m = p.size();
    // need[c] = cnt of letter 'a' + c in p
    vector<int> need(26, 0);
    for (char c : p) {
        need[c - 'a']++;
    }
    // window[c] = cnt of letter 'a' + c in s[i-m+1..i]
    vector<int> window(26, 0);
    vector<int> result;
    for (int i = 0; i < n; i++) {
        window[s[i] - 'a']++;
        // s[i - m] just left the size-m window
        if (i >= m) {
            window[s[i - m] - 'a']--;
        }
        if (window == need) {
            result.push_back(i - m + 1);
        }
    }
    return result;
}

void test(const string& label, const string& s, const string& p,
          const vector<int>& want) {
    cout << label << (findAnagrams(s, p) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("two-matches", "cbaebabacd", "abc", {0, 6});
    test("overlapping", "abab", "ab", {0, 1, 2});
    test("count-differs", "abba", "aab", {});
    test("p-longer", "ab", "abc", {});
    return 0;
}
