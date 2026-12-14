// LC 274 H-Index (Medium) — counting buckets capped at n
// citations[i] = citations of paper i
// return the largest h such that at least h papers have >= h citations each
//
// clarify:
// input sorted? -> no
// citations above n -> count as n, h can never exceed n
// no paper cited -> 0
// may modify input? -> not needed

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>

using std::cout;
using std::string;
using std::vector;
using std::min;

// core idea: bucket papers by min(citations, n); sum from the top until papers >= h
// T: O(n), S: O(n)
int hIndex(const vector<int>& citations) {
    int n = citations.size();
    // count[c] = papers with c citations; count[n] = papers with n or more
    vector<int> count(n + 1, 0);
    for (int cited : citations) {
        count[min(cited, n)]++;
    }
    // papers with at least h citations
    int papers = 0;
    for (int h = n; h > 0; h--) {
        papers += count[h];
        if (papers >= h) { return h; }
    }
    return 0;
}

void test(const string& label, const vector<int>& citations, int want) {
    cout << label << (hIndex(citations) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("mixed", {3, 0, 6, 1, 5}, 3);
    test("all-above-n", {10, 8}, 2);
    test("uncited", {0, 0}, 0);
    test("single", {1}, 1);
    return 0;
}
