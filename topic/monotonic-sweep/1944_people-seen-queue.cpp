// LC 1944 Number of Visible People in a Queue (Hard) — monotonic stack
// for each person count those to the right they see: all between are shorter than both
//
// clarify:
// equal heights -> cannot happen (given distinct); ties are not handled
// last person -> 0
// output -> one count per person, in queue order

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: from the right: i sees each height it pops plus the taller one left
// T: O(n), S: O(n)
vector<int> canSeePersonsCount(const vector<int>& heights) {
    int n = heights.size();
    vector<int> seen(n, 0);
    vector<int> stk;   // heights to the right of i that are not hidden, nearest on top
    for (int i = n - 1; i >= 0; i--) {
        while (!stk.empty() && stk.back() < heights[i]) {
            stk.pop_back();
            seen[i]++;
        }

        // the taller one that stopped the popping is still visible
        if (!stk.empty()) { seen[i]++; }
        stk.push_back(heights[i]);
    }

    return seen;
}

void test(const string& label, const vector<int>& heights, const vector<int>& want) {
    cout << label << (canSeePersonsCount(heights) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("descending", {3, 2, 1}, {1, 1, 0});
    test("valley", {5, 1, 2, 6}, {3, 1, 1, 0});
    test("peak", {4, 2, 3, 1}, {2, 1, 1, 0});
    test("single", {4}, {0});
}
