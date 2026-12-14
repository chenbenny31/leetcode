// LC 763 Partition Labels (Medium) — last occurrence of each letter
// split s into as many parts as possible, each letter in only one; return part sizes
//
// clarify:
// chars -> lowercase a-z only (26 slots)
// empty s -> {}
// output -> part sizes from left to right, not the substrs

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>

using std::cout;
using std::string;
using std::vector;
using std::max;

// core idea: a part can close once every letter in it has had its last occurrence
// T: O(n), S: O(1)
vector<int> partitionLabels(const string& s) {
    int n = s.size();
    vector<int> last(26, 0);   // last[c] = last idx of letter c in s
    for (int i = 0; i < n; i++) { last[s[i] - 'a'] = i; }
    vector<int> sizes;
    int start = 0;   // first idx of the cur part
    int end = 0;     // farthest last occurrence among letters in the cur part

    for (int i = 0; i < n; i++) {
        end = max(end, last[s[i] - 'a']);
        if (i == end) {
            sizes.push_back(end - start + 1);
            start = i + 1;
        }
    }

    return sizes;
}

void test(const string& label, const string& s, const vector<int>& want) {
    cout << label << (partitionLabels(s) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("two-parts", "ababcc", {4, 2});
    test("all-distinct", "abcd", {1, 1, 1, 1});
    test("one-part", "abca", {4});
    test("empty", "", {});
}
