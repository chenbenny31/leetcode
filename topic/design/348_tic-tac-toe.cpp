// LC 348 Design Tic-Tac-Toe (Medium) — signed line counts
// n x n board; move(row, col, player) returns the player who completes a row, column
// or diagonal with that mark, else 0
//
// clarify:
// taken cell or off the board -> not expected (LC), not checked
// player values -> 1 or 2
// no winner after the move -> 0
// moves after a win -> not expected, the counts are never reset

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: one signed count per row, column, diagonal: +1 player 1, -1 player 2
// T: O(1) per move, S: O(n)
class TicTacToe {
    int n;
    vector<int> rows;   // rows[r] = player 1 marks minus player 2 marks in row r
    vector<int> cols;   // same for each column
    int diag = 0;       // same for the main diagonal
    int anti = 0;       // same for the anti-diagonal

public:
    TicTacToe(int n) : n(n), rows(n, 0), cols(n, 0) {}

    // a line is won when its signed count reaches +n or -n
    int move(int row, int col, int player) {
        int d = player == 1 ? 1 : -1;
        rows[row] += d;
        cols[col] += d;
        if (row == col) { diag += d; }
        if (row + col == n - 1) { anti += d; }

        if (rows[row] == n * d || cols[col] == n * d) { return player; }
        if (diag == n * d || anti == n * d) { return player; }

        return 0;
    }
};

void check(bool ok, const string& label) {
    cout << label << (ok ? " PASS\n" : " FAIL\n");
}

int main() {
    TicTacToe t(3);
    t.move(0, 0, 1);
    t.move(1, 1, 2);
    t.move(0, 1, 1);
    check(t.move(2, 2, 2) == 0, "no-winner");
    check(t.move(0, 2, 1) == 1, "row");

    TicTacToe u(3);
    u.move(0, 0, 2);
    u.move(0, 1, 1);
    u.move(1, 1, 2);
    u.move(1, 0, 1);
    check(u.move(2, 2, 2) == 2, "diagonal");

    TicTacToe v(3);
    v.move(0, 2, 1);
    v.move(0, 0, 2);
    v.move(1, 1, 1);
    v.move(1, 0, 2);
    check(v.move(2, 0, 1) == 1, "anti-diagonal");
}
