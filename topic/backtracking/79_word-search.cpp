// LC 79 Word Search (Medium) — grid DFS backtracking
// is word a path of 4-adjacent cells in the board, each cell used at most once?
//
// clarify:
// may board change -> marked during the search, restored before returning
// empty word or board -> assumed non-empty
// letter case -> matters, chars are compared as they are

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// Does word[i..] spell a path starting at cell (r, c)? T: O(3^L), S: O(L) recursion.
bool dfs(vector<vector<char>>& board, const string& word, int r, int c, int i) {
    int m = board.size(), n = board[0].size(), len = word.size();
    if (r < 0 || r >= m || c < 0 || c >= n || board[r][c] != word[i]) { return false; }
    if (i + 1 == len) { return true; }
    char letter = board[r][c];
    // '#' marks the cell as used on the current path
    board[r][c] = '#';
    bool found = dfs(board, word, r + 1, c, i + 1) || dfs(board, word, r - 1, c, i + 1) ||
                 dfs(board, word, r, c + 1, i + 1) || dfs(board, word, r, c - 1, i + 1);
    board[r][c] = letter;
    return found;
}

// core idea: DFS from every cell, marking the cells on the cur path
// T: O(R*C*3^L) for word len L, S: O(L)
bool exist(vector<vector<char>>& board, string word) {
    int m = board.size(), n = board[0].size();
    for (int r = 0; r < m; r++) {
        for (int c = 0; c < n; c++) {
            if (dfs(board, word, r, c, 0)) { return true; }
        }
    }

    return false;
}

void test(const string& label, vector<vector<char>> board, const string& word,
          bool want) {
    cout << label << (exist(board, word) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("snake-path", {{'a', 'b'}, {'d', 'c'}}, "abcd", true);
    test("cell-reuse", {{'a', 'b'}}, "aba", false);
    test("missing-letter", {{'a', 'b'}, {'c', 'd'}}, "az", false);
    test("single-cell", {{'q'}}, "q", true);
}
