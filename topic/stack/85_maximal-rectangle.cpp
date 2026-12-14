// LC 85 Maximal Rectangle (Hard) — histogram per row + monotonic stack
// matrix of '0' / '1' chars; return the area of the largest rectangle of only '1'
//
// clarify:
// cell type -> chars, not ints
// empty matrix -> 0
// all zeros -> 0
// area fits in int -> yes

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>

using std::cout;
using std::string;
using std::vector;
using std::max;

// largest rectangle under the bars; T: O(n), S: O(n)
int largestInHistogram(const vector<int>& heights) {
    int n = heights.size();
    // idx of bars with strictly increasing heights
    vector<int> stk;
    int best = 0;
    for (int i = 0; i <= n; i++) {
        // the extra step i = n has height 0 and flushes the stack
        int cur = i < n ? heights[i] : 0;
        while (!stk.empty() && heights[stk.back()] >= cur) {
            int height = heights[stk.back()];
            stk.pop_back();
            // first lower bar on the left, -1 if none
            int left = stk.empty() ? -1 : stk.back();
            best = max(best, height * (i - left - 1));
        }
        stk.push_back(i);
    }
    return best;
}

// core idea: each row is the base of a histogram of the '1' runs that end on it
// T: O(R*C), S: O(C)
int maximalRectangle(const vector<vector<char>>& matrix) {
    if (matrix.empty()) { return 0; }
    int cols = matrix[0].size();
    // heights[c] = consecutive '1' in col c ending at the cur row
    vector<int> heights(cols, 0);
    int best = 0;
    for (const auto& row : matrix) {
        for (int c = 0; c < cols; c++) {
            if (row[c] == '1') {
                heights[c]++;
            } else {
                heights[c] = 0;
            }
        }
        best = max(best, largestInHistogram(heights));
    }
    return best;
}

void test(const string& label, const vector<vector<char>>& matrix, int want) {
    cout << label << (maximalRectangle(matrix) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("mixed", {{'1', '0', '1', '1'}, {'1', '1', '1', '1'}, {'0', '1', '1', '1'}}, 6);
    test("broken-col", {{'1'}, {'0'}, {'1'}}, 1);
    test("all-zeros", {{'0', '0'}}, 0);
    test("empty", {}, 0);
    return 0;
}
