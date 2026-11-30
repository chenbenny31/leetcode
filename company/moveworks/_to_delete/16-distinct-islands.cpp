// 16 · Number of Distinct Islands (ServiceNow 2025, asked iterative; Medium) — LC 694
// grid of 0 / 1; an island is a group of 4-connected 1s. Two islands are the same if
// one can be translated (no rotation, no reflection) to equal the other. Return the
// num of distinct island shapes
//
// clarify:
// same shape -> translation only (rotations and reflections are LC 711)
// iterative -> the 2025 report asked for no recursion: BFS with a queue
// can the grid be changed -> assume yes (visited = set the cell to 0); else a seen grid
// empty grid -> 0

#include <iostream>
#include <vector>
#include <string>
#include <queue>
#include <set>
#include <utility>
#include <algorithm>
using std::cout;
using std::string;
using std::vector;
using std::queue;
using std::set;
using std::pair;
using std::sort;

// core idea: BFS each island from its first cell in row-major order and record every
// cell as an offset (r - r0, c - c0); sort the offsets so the key does not depend on
// the visit order; a set of keys counts the shapes
// T: O(R * C * log(R * C)), S: O(R * C)
int numDistinctIslands(vector<vector<int>> grid) {
    int rows = grid.size();
    if (rows == 0) { return 0; }
    int cols = grid[0].size();
    // every shape seen so far, as its sorted list of offsets
    set<vector<pair<int, int>>> shapes;
    int dr[4] = {1, -1, 0, 0};
    int dc[4] = {0, 0, 1, -1};
    for (int r0 = 0; r0 < rows; r0++) {
        for (int c0 = 0; c0 < cols; c0++) {
            if (grid[r0][c0] != 1) { continue; }
            vector<pair<int, int>> shape;
            queue<pair<int, int>> q;
            // 0 = water or visited; a cell is marked when it is pushed
            grid[r0][c0] = 0;
            q.push({r0, c0});
            while (!q.empty()) {
                auto [r, c] = q.front();
                q.pop();
                shape.push_back({r - r0, c - c0});
                for (int k = 0; k < 4; k++) {
                    int nr = r + dr[k];
                    int nc = c + dc[k];
                    if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) { continue; }
                    if (grid[nr][nc] != 1) { continue; }
                    grid[nr][nc] = 0;
                    q.push({nr, nc});
                }
            }
            sort(shape.begin(), shape.end());
            shapes.insert(shape);
        }
    }
    return shapes.size();
}

void test(const string& label, const vector<vector<int>>& grid, int want) {
    cout << label << (numDistinctIslands(grid) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("empty", {}, 0);
    test("no-land", {{0}}, 0);
    test("one-cell", {{1}}, 1);
    test("same-shape-twice", {{1, 0, 1}}, 1);
    test("diagonal-not-connected", {{1, 0}, {0, 1}}, 1);
    test("different-sizes", {{1, 1, 0, 1}}, 2);
    test("translated-domino", {{1, 1, 0}, {0, 0, 0}, {0, 1, 1}}, 1);
    test("rotation-differs", {{1, 1, 0, 1}, {0, 0, 0, 1}}, 2);
}

// follow-up:
// 1. recursive DFS -> shorter; record the path with a direction char plus a "back"
//    char after each child, so the string is the shape key
// 2. rotations and reflections count as the same (LC 711) -> make all 8 transforms,
//    normalize each, take the smallest as the key
// 3. count islands only (LC 200) -> same BFS, no shape key
