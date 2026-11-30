// 04 · Game of Life (game-style DSA, Medium) — LC 289, in place with two-bit states
// board of 0 (dead) and 1 (live); update every cell at the same time: a live cell with
// 2 or 3 live neighbors lives, otherwise dies; a dead cell with exactly 3 live
// neighbors becomes live. 8 neighbors; cells outside the board are dead
//
// clarify:
// in place? -> LC asks for it; a copy of the board is O(m * n) extra and also fine
// edges -> no wrap-around (the torus board is a follow-up)
// empty board -> nothing to do

#include <iostream>
#include <vector>
#include <string>
using std::cout;
using std::string;
using std::vector;

// core idea: bit 0 = state now, bit 1 = next state. Neighbors are read with & 1, so a
// cell already updated still shows its old state; at the end shift every cell right
// T: O(m * n), S: O(1)
void gameOfLife(vector<vector<int>>& board) {
    int m = board.size();
    if (m == 0) { return; }
    int n = board[0].size();
    for (int r = 0; r < m; r++) {
        for (int c = 0; c < n; c++) {
            int live = 0;
            for (int dr = -1; dr <= 1; dr++) {
                for (int dc = -1; dc <= 1; dc++) {
                    if (dr == 0 && dc == 0) { continue; }
                    int nr = r + dr;
                    int nc = c + dc;
                    if (nr < 0 || nr >= m || nc < 0 || nc >= n) { continue; }
                    live += board[nr][nc] & 1;
                }
            }
            bool alive = board[r][c] & 1;
            if ((alive && (live == 2 || live == 3)) || (!alive && live == 3)) {
                board[r][c] |= 2;
            }
        }
    }
    for (auto& row : board) {
        for (int& cell : row) { cell >>= 1; }
    }
}

void test(const string& label, vector<vector<int>> board,
          const vector<vector<int>>& want) {
    gameOfLife(board);
    cout << label << (board == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("empty", {}, {});
    test("lonely-dies", {{1}}, {{0}});
    test("dead-stays", {{0}}, {{0}});
    test("two-neighbors-no-birth", {{1, 0, 1}}, {{0, 0, 0}});
    test("birth-with-3", {{1, 1}, {1, 0}}, {{1, 1}, {1, 1}});
    test("block-stays", {{1, 1}, {1, 1}}, {{1, 1}, {1, 1}});
    test("overcrowded", {{1, 1, 1}, {1, 1, 1}, {1, 1, 1}},
         {{1, 0, 1}, {0, 0, 0}, {1, 0, 1}});
    test("blinker", {{0, 1, 0}, {0, 1, 0}, {0, 1, 0}}, {{0, 0, 0}, {1, 1, 1}, {0, 0, 0}});
}

// follow-up:
// 1. not in place -> copy the board, read the copy, write the board
// 2. torus (edges wrap) -> nr = (r + dr + m) % m, nc = (c + dc + n) % n
// 3. infinite board, few live cells -> set of live cells; count neighbors only around
//    live cells with a hash map cell -> count
// 4. k generations -> loop k times; a repeated board (hash it) means a cycle
