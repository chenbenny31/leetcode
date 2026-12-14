// LC 767 Reorganize String (Medium) — max-heap, two letters per round
// rearrange s so that no two adjacent chars are equal; return any such arrangement, or
// "" if impossible
//
// clarify:
// chars -> lowercase a-z only
// impossible -> return ""
// several answers -> any one
// single char -> returned as is

#include <iostream>
#include <vector>
#include <string>
#include <queue>
#include <algorithm>

using std::cout;
using std::string;
using std::vector;
using std::priority_queue;
using std::pair;
using std::sort;

// core idea: each round place the two most frequent distinct letters
// T: O(n log 26), S: O(26) besides the answer
string reorganizeString(string s) {
    vector<int> cnt(26, 0);   // cnt[c] = occurrences of 'a' + c
    for (char ch : s) { cnt[ch - 'a']++; }

    priority_queue<pair<int, char>> heap;   // (copies left, letter), most copies on top
    for (int c = 0; c < 26; c++) {
        if (cnt[c] > 0) { heap.push({cnt[c], (char)('a' + c)}); }
    }

    string res;
    while (heap.size() >= 2) {
        auto [cntA, a] = heap.top();
        heap.pop();
        auto [cntB, b] = heap.top();
        heap.pop();
        res += a;
        res += b;
        if (cntA > 1) { heap.push({cntA - 1, a}); }
        if (cntB > 1) { heap.push({cntB - 1, b}); }
    }

    // one letter may be left over; it fits only if it has a single copy
    if (heap.empty()) { return res; }
    if (heap.top().first > 1) { return ""; }
    return res + heap.top().second;
}

void test(const string& label, const string& s, bool possible) {
    string got = reorganizeString(s);
    bool ok = true;

    if (!possible) {
        ok = got.empty();
    } else {
        string a = got, b = s;
        sort(a.begin(), a.end());
        sort(b.begin(), b.end());
        ok = a == b;
        int n = got.size();
        for (int i = 1; i < n; i++) {
            if (got[i] == got[i - 1]) { ok = false; }
        }
    }

    cout << label << (ok ? " PASS\n" : " FAIL\n");
}

int main() {
    test("possible", "aabbc", true);
    test("too-many", "aaab", false);
    test("single", "a", true);
    test("exact-half", "aaabb", true);
}
