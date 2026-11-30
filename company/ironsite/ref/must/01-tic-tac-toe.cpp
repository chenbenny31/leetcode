// 01 · Design Tic-Tac-Toe (game-style DSA, Medium) — LC 348, line counts
// n x n board; players 1 and 2 take turns; move(row, col, player) places a mark and
// returns the player who now has n in a row (a row, a column or either diagonal), else 0
//
// clarify:
// moves are valid -> the cell is empty and in range (LC guarantees it; ask)
// after a win -> no more moves come (assumption)
// O(1) per move? -> counts instead of a board scan; scanning the 4 lines is O(n), also ok
// diagonals -> main (row == col) and anti (row + col == n - 1)

#include <iostream>
#include <vector>
#include <string>
#include <cstdlib>
using std::cout;
using std::string;
using std::vector;
using std::abs;

// core idea: player 1 adds +1 and player 2 adds -1 to the counter of its row, its
// column and its diagonals; a counter at +n or -n is a full line of one player
// T: O(1) per move, S: O(n)
class TicTacToe {
    int n;
    // rows[r] = (marks of player 1) - (marks of player 2) in row r
    vector<int> rows;
    vector<int> cols;
    int diag = 0;
    int anti = 0;

public:
    TicTacToe(int size) : n(size), rows(size, 0), cols(size, 0) {}

    int move(int row, int col, int player) {
        int add = (player == 1) ? 1 : -1;
        rows[row] += add;
        cols[col] += add;
        if (row == col) { diag += add; }
        if (row + col == n - 1) { anti += add; }
        bool won = abs(rows[row]) == n || abs(cols[col]) == n;
        won = won || abs(diag) == n || abs(anti) == n;
        return won ? player : 0;
    }
};

// plays {row, col, player} moves in order; returns what the last move returned
int play(int n, const vector<vector<int>>& moves) {
    TicTacToe game(n);
    int result = 0;
    for (const auto& m : moves) { result = game.move(m[0], m[1], m[2]); }
    return result;
}

void test(const string& label, int n, const vector<vector<int>>& moves, int want) {
    cout << label << (play(n, moves) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("one-cell", 1, {{0, 0, 1}}, 1);
    test("row", 2, {{0, 0, 1}, {1, 0, 2}, {0, 1, 1}}, 1);
    test("column", 2, {{0, 0, 2}, {0, 1, 1}, {1, 0, 2}}, 2);
    test("diagonal", 2, {{0, 0, 1}, {0, 1, 2}, {1, 1, 1}}, 1);
    test("anti-diagonal", 2, {{0, 1, 1}, {0, 0, 2}, {1, 0, 1}}, 1);
    test("mixed-line", 2, {{0, 0, 1}, {0, 1, 2}}, 0);
    test("no-win-yet", 3, {{0, 0, 1}, {1, 1, 2}, {0, 1, 1}}, 0);
}

// follow-up:
// 1. bigger board, k in a row wins -> count from the last move in 4 directions (must/02)
// 2. undo(row, col, player) -> subtract the same add from the same counters
// 3. reject invalid moves -> keep the board; refuse a taken cell or a wrong turn
// 4. who wins with perfect play on 3 x 3 -> minimax over the boards, memo by board
