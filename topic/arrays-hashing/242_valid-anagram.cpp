// LC 242 Valid Anagram (Easy) — one count array, +1 for s and -1 for t
// return true if t uses exactly the same letters as s, each the same number of times
//
// clarify:
// charset -> lowercase only, 26 slots
// different len -> false
// both empty -> true
// Unicode -> hash map of code point -> count instead of 26 slots

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: equal len and every letter's balance ends at 0
// T: O(n), S: O(1)
bool isAnagram(const string& s, const string& t) {
    if (s.size() != t.size()) { return false; }
    // balance[c] = cnt of letter 'a' + c in s minus its cnt in t
    vector<int> balance(26, 0);
    int n = s.size();
    for (int i = 0; i < n; i++) {
        balance[s[i] - 'a']++;
        balance[t[i] - 'a']--;
    }
    for (int diff : balance) {
        if (diff != 0) { return false; }
    }
    return true;
}

void test(const string& label, const string& s, const string& t, bool want) {
    cout << label << (isAnagram(s, t) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("anagram", "abca", "caab", true);
    test("count-differs", "aab", "abb", false);
    test("len-differs", "ab", "abb", false);
    test("empty", "", "", true);
    return 0;
}
