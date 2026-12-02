// 09 · Valid Tic-Tac-Toe State (game-style DSA, Medium) — LC 794, counts + who won
// board = 3 strs of 3 chars 'X', 'O', ' '. X moves first, players alternate, and the
// game stops as soon as someone wins. Return true if this board can happen in a game
//
// clarify:
// counts -> x == o (O moved last, or no moves) or x == o + 1 (X moved last)
// X won -> X moved last, so x == o + 1
// O won -> O moved last, so x == o
// both won -> impossible; the two rules above already rule it out

#include <iostream>
#include <vector>
#include <string>
using std::cout;
using std::string;
using std::vector;

// does p own a full row, column or diagonal
bool wins(const vector<string>& b, char p) {
    for (int i = 0; i < 3; i++) {
        if (b[i][0] == p && b[i][1] == p && b[i][2] == p) { return true; }
        if (b[0][i] == p && b[1][i] == p && b[2][i] == p) { return true; }
    }
    if (b[0][0] == p && b[1][1] == p && b[2][2] == p) { return true; }
    return b[0][2] == p && b[1][1] == p && b[2][0] == p;
}

// core idea: the counts must fit the turn order, and a winner must have moved last
// T: O(1), S: O(1)
bool validTicTacToe(const vector<string>& board) {
    int x = 0;
    int o = 0;
    for (const string& row : board) {
        for (char ch : row) {
            if (ch == 'X') { x++; }
            if (ch == 'O') { o++; }
        }
    }
    if (x != o && x != o + 1) { return false; }
    if (wins(board, 'X') && x != o + 1) { return false; }
    if (wins(board, 'O') && x != o) { return false; }
    return true;
}

void test(const string& label, const vector<string>& board, bool want) {
    cout << label << (validTicTacToe(board) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("empty", {"   ", "   ", "   "}, true);
    test("x-moved-last", {"X  ", "   ", "   "}, true);
    test("o-moved-last", {"XO ", "   ", "   "}, true);
    test("o-first", {"O  ", "   ", "   "}, false);
    test("x-twice", {"XX ", "   ", "   "}, false);
    test("x-won", {"XXX", "OO ", "   "}, true);
    test("o-moved-after-x-won", {"XXX", "OO ", "O  "}, false);
    test("both-won", {"XXX", "OOO", "   "}, false);
    test("o-won", {"OOO", "XX ", "X  "}, true);
    test("x-moved-after-o-won", {"OOO", "XX ", "XX "}, false);
}

// follow-up:
// 1. n x n, k in a row -> same count rules; the win check scans 4 directions
// 2. whose turn is next -> x == o means X, else O
// 3. count reachable boards -> DFS over the games from the empty board, set of boards
