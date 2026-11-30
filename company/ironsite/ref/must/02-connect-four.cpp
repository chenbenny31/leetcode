// 02 · Connect Four (game-style DSA classic, Medium) — count from the last piece
// rows x cols board, empty at the start; drop(col, player) lets the piece fall to the
// lowest empty cell of col. Return the player if that piece makes k in a line
// (horizontal, vertical or diagonal), 0 if not, -1 if the move is invalid
//
// clarify:
// invalid -> col out of range or full: return -1, board unchanged (assumption)
// k -> 4 in the real game; kept a parameter
// turns -> not enforced here, the caller alternates (ask)
// only the new piece is checked -> any new line must go through it

#include <iostream>
#include <vector>
#include <string>
using std::cout;
using std::string;
using std::vector;

class ConnectFour {
    int rows;
    int cols;
    int k;
    // board[r][c] = 0 empty, else the player; row 0 is the bottom
    vector<vector<int>> board;
    // height[c] = num of pieces in column c = row the next piece lands in
    vector<int> height;

    // pieces of player in a line from (r, c) going (dr, dc), (r, c) itself not counted
    int countDir(int r, int c, int dr, int dc, int player) {
        int count = 0;
        r += dr;
        c += dc;
        while (r >= 0 && r < rows && c >= 0 && c < cols && board[r][c] == player) {
            count++;
            r += dr;
            c += dc;
        }
        return count;
    }

public:
    ConnectFour(int r, int c, int need)
        : rows(r), cols(c), k(need), board(r, vector<int>(c, 0)), height(c, 0) {}

    // core idea: the piece lands at row height[col]; for each of the 4 line directions
    // count the same player both ways from it
    // T: O(k) per drop, S: O(rows * cols)
    int drop(int col, int player) {
        if (col < 0 || col >= cols || height[col] == rows) { return -1; }
        int r = height[col];
        height[col]++;
        board[r][col] = player;
        // one direction per line: horizontal, vertical, two diagonals
        int dirs[4][2] = {{0, 1}, {1, 0}, {1, 1}, {1, -1}};
        for (auto& d : dirs) {
            int line = 1 + countDir(r, col, d[0], d[1], player);
            line += countDir(r, col, -d[0], -d[1], player);
            if (line >= k) { return player; }
        }
        return 0;
    }
};

// plays {col, player} drops in order; returns what the last drop returned
int play(int rows, int cols, int k, const vector<vector<int>>& moves) {
    ConnectFour game(rows, cols, k);
    int result = 0;
    for (const auto& m : moves) { result = game.drop(m[0], m[1]); }
    return result;
}

void test(const string& label, int rows, int cols, int k,
          const vector<vector<int>>& moves, int want) {
    cout << label << (play(rows, cols, k, moves) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("one-piece-k1", 1, 1, 1, {{0, 1}}, 1);
    test("horizontal", 1, 2, 2, {{0, 1}, {1, 1}}, 1);
    test("vertical", 2, 1, 2, {{0, 1}, {0, 1}}, 1);
    test("diagonal", 2, 2, 2, {{0, 1}, {1, 2}, {1, 1}}, 1);
    test("anti-diagonal", 2, 2, 2, {{1, 1}, {0, 2}, {0, 1}}, 1);
    test("last-piece-in-middle", 1, 3, 3, {{0, 1}, {2, 1}, {1, 1}}, 1);
    test("blocked-by-other", 1, 3, 2, {{0, 1}, {1, 2}, {2, 1}}, 0);
    test("column-full", 1, 1, 2, {{0, 1}, {0, 2}}, -1);
    test("out-of-range", 1, 1, 2, {{5, 1}}, -1);
}

// follow-up:
// 1. enforce turns -> store the next player, return -1 for a drop out of turn
// 2. draw -> count pieces; rows * cols pieces and no win means a draw
// 3. undo -> stack of columns; pop: height[c]--, clear board[height[c]][c]
// 4. gomoku (no gravity) -> place at (r, c), same 4-direction count
// 5. computer player -> try each column, score it, minimax a few plies deep
