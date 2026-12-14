// LC 130 Surrounded Regions (Medium) — BFS from the border
// in place, flip every 'O' region not 4-connected to the border into 'X'
//
// clarify:
// connectivity -> 4 directions, a diagonal does not link
// output -> the board is modified in place
// cells -> only 'X' and 'O' ('S' is the temporary mark)
// empty board -> not expected (LC: m, n >= 1)

#include <iostream>
#include <vector>
#include <string>
#include <queue>
#include <utility>

using std::cout;
using std::string;
using std::vector;
using std::queue;
using std::pair;

// core idea: mark the 'O's reachable from the border as safe, then flip the rest
// T: O(R*C), S: O(R*C)
void solve(vector<vector<char>>& board) {
    int m = board.size(), n = board[0].size();
    const int dirs[4][2] = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
    queue<pair<int, int>> q;   // safe cells whose neighbors are not checked yet

    for (int r = 0; r < m; r++) {
        for (int c = 0; c < n; c++) {
            bool border = r == 0 || r == m - 1 || c == 0 || c == n - 1;
            if (border && board[r][c] == 'O') {
                board[r][c] = 'S';
                q.push({r, c});
            }
        }
    }

    while (!q.empty()) {
        auto [r, c] = q.front();
        q.pop();
        for (const auto& d : dirs) {
            int nr = r + d[0], nc = c + d[1];
            if (nr < 0 || nr >= m || nc < 0 || nc >= n) { continue; }
            if (board[nr][nc] != 'O') { continue; }
            board[nr][nc] = 'S';
            q.push({nr, nc});
        }
    }

    for (auto& row : board) {
        for (char& cell : row) {
            if (cell == 'O') { cell = 'X'; }
            else if (cell == 'S') { cell = 'O'; }
        }
    }
}

void test(const string& label, vector<vector<char>> board,
          const vector<vector<char>>& want) {
    solve(board);
    cout << label << (board == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("flip", {{'X', 'X', 'X'}, {'X', 'O', 'X'}, {'X', 'X', 'X'}},
         {{'X', 'X', 'X'}, {'X', 'X', 'X'}, {'X', 'X', 'X'}});
    test("border-linked", {{'X', 'X', 'X'}, {'X', 'O', 'X'}, {'X', 'O', 'X'}},
         {{'X', 'X', 'X'}, {'X', 'O', 'X'}, {'X', 'O', 'X'}});
    test("diagonal-only", {{'O', 'X', 'X'}, {'X', 'O', 'X'}, {'X', 'X', 'X'}},
         {{'O', 'X', 'X'}, {'X', 'X', 'X'}, {'X', 'X', 'X'}});
}
