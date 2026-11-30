// 07 · 2048, One Move (game-style DSA classic, Medium) — slide, merge once, pad
// n x n board of tiles, 0 = empty. slideBoard(board, dir), dir in 'L' 'R' 'U' 'D',
// slides every tile as far as it goes; two equal tiles that meet merge into their sum.
// A tile merges at most once per move, and the pair nearest the wall merges first:
// [2, 2, 2, 0] left -> [4, 2, 0, 0]; [2, 2, 2, 2] left -> [4, 4, 0, 0]
//
// clarify:
// new random tile after the move -> not part of this function (follow-up)
// score -> not asked (follow-up)
// nothing can move -> the board comes back unchanged

#include <iostream>
#include <vector>
#include <string>
#include <utility>
using std::cout;
using std::string;
using std::vector;
using std::pair;

// one line slid toward idx 0: drop the zeros, merge equal neighbors once, pad with 0
// T: O(n), S: O(n)
vector<int> slideLine(const vector<int>& line) {
    vector<int> tiles;
    for (int v : line) {
        if (v != 0) { tiles.push_back(v); }
    }
    int k = tiles.size();
    vector<int> out;
    int i = 0;
    while (i < k) {
        if (i + 1 < k && tiles[i] == tiles[i + 1]) {
            // both tiles are used up, so the new tile cannot merge again this move
            out.push_back(2 * tiles[i]);
            i += 2;
        } else {
            out.push_back(tiles[i]);
            i++;
        }
    }
    out.resize(line.size(), 0);
    return out;
}

// core idea: read each row or column starting at the wall the tiles move toward,
// slide that line toward idx 0, write it back to the same cells
// T: O(n^2), S: O(n)
vector<vector<int>> slideBoard(vector<vector<int>> board, char dir) {
    int n = board.size();
    for (int i = 0; i < n; i++) {
        // cells of line i, the one at the wall first
        vector<pair<int, int>> cells;
        for (int j = 0; j < n; j++) {
            if (dir == 'L') { cells.push_back({i, j}); }
            if (dir == 'R') { cells.push_back({i, n - 1 - j}); }
            if (dir == 'U') { cells.push_back({j, i}); }
            if (dir == 'D') { cells.push_back({n - 1 - j, i}); }
        }
        vector<int> line;
        for (auto [r, c] : cells) { line.push_back(board[r][c]); }
        vector<int> slid = slideLine(line);
        for (int j = 0; j < n; j++) { board[cells[j].first][cells[j].second] = slid[j]; }
    }
    return board;
}

void testLine(const string& label, const vector<int>& line, const vector<int>& want) {
    cout << label << (slideLine(line) == want ? " PASS\n" : " FAIL\n");
}

void test(const string& label, const vector<vector<int>>& board, char dir,
          const vector<vector<int>>& want) {
    cout << label << (slideBoard(board, dir) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    testLine("empty", {0, 0}, {0, 0});
    testLine("slide", {0, 2}, {2, 0});
    testLine("no-merge", {2, 4}, {2, 4});
    testLine("merge", {2, 2}, {4, 0});
    testLine("merge-over-gap", {2, 0, 2}, {4, 0, 0});
    testLine("merge-once", {2, 2, 2, 0}, {4, 2, 0, 0});
    testLine("two-pairs", {2, 2, 2, 2}, {4, 4, 0, 0});
    testLine("new-tile-stays", {4, 2, 2}, {4, 4, 0});
    test("left", {{0, 2}, {2, 2}}, 'L', {{2, 0}, {4, 0}});
    test("right", {{0, 2}, {2, 2}}, 'R', {{0, 2}, {0, 4}});
    test("up", {{0, 2}, {2, 2}}, 'U', {{2, 4}, {0, 0}});
    test("down", {{0, 2}, {2, 2}}, 'D', {{0, 0}, {2, 4}});
    test("right-merges-near-wall", {{2, 2, 2}, {0, 0, 0}, {0, 0, 0}}, 'R',
         {{0, 2, 4}, {0, 0, 0}, {0, 0, 0}});
}

// follow-up:
// 1. score -> slideLine also returns the sum of the merged tiles
// 2. did anything move -> compare the board before and after; only then add a tile
// 3. add a tile -> collect the empty cells, pick one with rand() % size, put 2 (or 4)
// 4. game over -> no empty cell and no two equal neighbors in any row or column
