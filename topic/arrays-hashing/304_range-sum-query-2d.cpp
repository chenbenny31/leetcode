// LC 304 Range Sum Query 2D - Immutable (Medium) — 2D prefix sums
// sumRegion(r1, c1, r2, c2): sum of the rectangle from (r1, c1) to (r2, c2), inclusive
//
// clarify:
// matrix changes? -> no, so precompute once
// matrix empty -> assume at least 1x1
// corners in range and r1 <= r2, c1 <= c2 -> yes
// sum overflow -> assume fits in int

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: big rectangle - strip above - strip left + corner removed twice
// T: O(R*C) build, O(1) per query, S: O(R*C)
class NumMatrix {
    // prefix[r][c] = sum of the first r rows x first c cols
    vector<vector<int>> prefix;

public:
    NumMatrix(const vector<vector<int>>& matrix) {
        int rows = matrix.size();
        int cols = matrix[0].size();
        prefix.assign(rows + 1, vector<int>(cols + 1, 0));
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                prefix[r + 1][c + 1] =
                    matrix[r][c] + prefix[r][c + 1] + prefix[r + 1][c] - prefix[r][c];
            }
        }
    }

    int sumRegion(int r1, int c1, int r2, int c2) {
        return prefix[r2 + 1][c2 + 1] - prefix[r1][c2 + 1] - prefix[r2 + 1][c1]
             + prefix[r1][c1];
    }
};

void check(bool ok, const string& label) {
    cout << label << (ok ? " PASS\n" : " FAIL\n");
}

int main() {
    NumMatrix grid({{1, 2, 3}, {4, 5, 6}, {7, 8, 9}});
    check(grid.sumRegion(0, 0, 2, 2) == 45, "whole");
    check(grid.sumRegion(1, 1, 2, 2) == 28, "inner");
    check(grid.sumRegion(0, 1, 1, 1) == 7, "one-col");
    check(grid.sumRegion(2, 0, 2, 0) == 7, "one-cell");
    return 0;
}
