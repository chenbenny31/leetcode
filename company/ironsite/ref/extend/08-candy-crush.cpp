// 08 · Candy Crush (game-style DSA, Medium) — LC 723, mark, crush, drop, repeat
// board of candy types > 0. Repeat until stable: every run of 3 or more equal candies
// in a row or a column is crushed at the same time (set to 0); then the candies fall
// into the empty cells below them in their column. Return the stable board
//
// clarify:
// runs found at the same time -> mark everything first, crush after (an L shape
//   crushes both arms)
// gravity -> per column, toward the bottom row
// runs longer than 3 -> crushed whole

#include <iostream>
#include <vector>
#include <string>
#include <cstdlib>
using std::cout;
using std::string;
using std::vector;
using std::abs;

// core idea: mark a crushed cell by making it negative, so abs still shows its type for
// the other runs found this round; then drop each column with a write idx from the
// bottom; loop while a round crushed something
// T: O((m * n)^2) worst case: O(m * n) per round, up to O(m * n) rounds; S: O(1)
vector<vector<int>> candyCrush(vector<vector<int>> board) {
    int m = board.size();
    int n = board[0].size();
    bool crushed = true;
    while (crushed) {
        crushed = false;
        // horizontal runs of 3; a longer run is covered by overlapping windows
        for (int r = 0; r < m; r++) {
            for (int c = 0; c + 2 < n; c++) {
                int v = abs(board[r][c]);
                if (v != 0 && abs(board[r][c + 1]) == v && abs(board[r][c + 2]) == v) {
                    board[r][c] = -v;
                    board[r][c + 1] = -v;
                    board[r][c + 2] = -v;
                    crushed = true;
                }
            }
        }
        // vertical runs of 3
        for (int r = 0; r + 2 < m; r++) {
            for (int c = 0; c < n; c++) {
                int v = abs(board[r][c]);
                if (v != 0 && abs(board[r + 1][c]) == v && abs(board[r + 2][c]) == v) {
                    board[r][c] = -v;
                    board[r + 1][c] = -v;
                    board[r + 2][c] = -v;
                    crushed = true;
                }
            }
        }
        // drop: keep the positive cells from the bottom up, fill the rest with 0
        for (int c = 0; c < n; c++) {
            int write = m - 1;
            for (int r = m - 1; r >= 0; r--) {
                if (board[r][c] > 0) {
                    board[write][c] = board[r][c];
                    write--;
                }
            }
            for (int r = write; r >= 0; r--) { board[r][c] = 0; }
        }
    }
    return board;
}

void test(const string& label, const vector<vector<int>>& board,
          const vector<vector<int>>& want) {
    cout << label << (candyCrush(board) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("row-of-3", {{1, 1, 1}}, {{0, 0, 0}});
    test("column-of-3", {{1}, {1}, {1}}, {{0}, {0}, {0}});
    test("run-of-4", {{1, 1, 1, 1}}, {{0, 0, 0, 0}});
    test("two-stay", {{1, 1, 2}}, {{1, 1, 2}});
    test("falls", {{2}, {1}, {1}, {1}}, {{0}, {0}, {0}, {2}});
    test("chain-reaction", {{1}, {2}, {2}, {2}, {1}, {1}},
         {{0}, {0}, {0}, {0}, {0}, {0}});
    test("l-shape-same-time", {{1, 1, 1}, {1, 2, 3}, {1, 3, 2}},
         {{0, 0, 0}, {0, 2, 3}, {0, 3, 2}});
}

// follow-up:
// 1. score -> add the num of crushed cells per round
// 2. the player swaps two cells -> swap, run one round; no crush means undo the swap
// 3. new candies fall from the top -> fill the 0 cells of each column with random types
