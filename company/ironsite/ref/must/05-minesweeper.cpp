// 05 · Minesweeper (game-style DSA, Medium) — LC 529, reveal with BFS
// board chars: 'M' mine, 'E' unrevealed empty, 'B' revealed blank, '1'-'8' revealed
// count, 'X' revealed mine. click = {r, c} on an 'M' or 'E'. Return the board after the
// click: a mine becomes 'X'; an empty cell with k adjacent mines becomes digit k; one
// with none becomes 'B' and reveals its 8 neighbors the same way
//
// clarify:
// the click is on 'M' or 'E' -> LC guarantees it
// neighbors -> all 8 directions
// a digit stops the spread; only 'B' cells spread
// big blank area -> BFS with a queue, so no deep recursion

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

// mines among the 8 neighbors of (r, c)
int adjacentMines(const vector<vector<char>>& board, int r, int c) {
    int m = board.size();
    int n = board[0].size();
    int mines = 0;
    for (int dr = -1; dr <= 1; dr++) {
        for (int dc = -1; dc <= 1; dc++) {
            int nr = r + dr;
            int nc = c + dc;
            if (nr < 0 || nr >= m || nc < 0 || nc >= n) { continue; }
            if (board[nr][nc] == 'M') { mines++; }
        }
    }
    return mines;
}

// core idea: BFS from the click; a popped cell becomes a digit or 'B', and only a 'B'
// pushes its unrevealed neighbors. A cell is set to 'B' when pushed, so it is pushed once
// T: O(m * n), S: O(m * n)
vector<vector<char>> updateBoard(vector<vector<char>> board, const vector<int>& click) {
    int r = click[0];
    int c = click[1];
    if (board[r][c] == 'M') {
        board[r][c] = 'X';
        return board;
    }
    int m = board.size();
    int n = board[0].size();
    // revealed cells whose neighbors are not handled yet
    queue<pair<int, int>> q;
    board[r][c] = 'B';
    q.push({r, c});
    while (!q.empty()) {
        auto [cr, cc] = q.front();
        q.pop();
        int mines = adjacentMines(board, cr, cc);
        if (mines > 0) {
            board[cr][cc] = '0' + mines;
            continue;
        }
        for (int dr = -1; dr <= 1; dr++) {
            for (int dc = -1; dc <= 1; dc++) {
                int nr = cr + dr;
                int nc = cc + dc;
                if (nr < 0 || nr >= m || nc < 0 || nc >= n) { continue; }
                if (board[nr][nc] != 'E') { continue; }
                board[nr][nc] = 'B';
                q.push({nr, nc});
            }
        }
    }
    return board;
}

void test(const string& label, const vector<vector<char>>& board,
          const vector<int>& click, const vector<vector<char>>& want) {
    cout << label << (updateBoard(board, click) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("click-mine", {{'M'}}, {0, 0}, {{'X'}});
    test("one-cell-blank", {{'E'}}, {0, 0}, {{'B'}});
    test("digit", {{'E', 'M'}}, {0, 0}, {{'1', 'M'}});
    test("diagonal-counts", {{'E', 'E'}, {'E', 'M'}}, {0, 0},
         {{'1', 'E'}, {'E', 'M'}});
    test("count-two", {{'M', 'E', 'M'}}, {0, 1}, {{'M', '2', 'M'}});
    test("blank-spreads", {{'E', 'E', 'E'}}, {0, 0}, {{'B', 'B', 'B'}});
    test("digit-stops-spread", {{'E', 'E', 'M', 'E'}}, {0, 0}, {{'B', '1', 'M', 'E'}});
}

// follow-up:
// 1. recursive DFS -> shorter; a 1000 x 1000 blank board may overflow the stack
// 2. generate the board -> place mines at random distinct cells, then digits per cell
// 3. first click is never a mine -> place the mines after the first click, skip that cell
// 4. game won -> track unrevealed non-mine cells; 0 left means won
