// LC 773 Sliding Puzzle (Hard) — BFS over board states
// on a 2 x 3 board a move swaps 0 with an adjacent tile; fewest moves to reach
// [[1,2,3],[4,5,0]], or -1 if impossible
//
// clarify:
// already solved -> 0
// unreachable (half of all boards) -> -1
// tiles -> 0..5 once each, assumed (given)
// input board -> not changed

#include <iostream>
#include <vector>
#include <string>
#include <queue>
#include <unordered_set>
#include <utility>

using std::cout;
using std::string;
using std::vector;
using std::queue;
using std::unordered_set;
using std::swap;

// core idea: flatten the board to a str; BFS depth = num of moves
// T: O(6!), S: O(6!)
int slidingPuzzle(vector<vector<int>>& board) {
    // graph[i] = flat positions adjacent to position i in the 2 x 3 board
    vector<vector<int>> graph = {{1, 3}, {0, 2, 4}, {1, 5}, {0, 4}, {1, 3, 5}, {2, 4}};
    string start;
    for (const auto& row : board) {
        for (int x : row) { start += char('0' + x); }
    }

    queue<string> q;                // states in non-decreasing move count
    unordered_set<string> seen;     // states already queued
    q.push(start);
    seen.insert(start);

    for (int moves = 0; !q.empty(); moves++) {
        int width = q.size();       // the states at this depth
        for (int w = 0; w < width; w++) {
            string cur = q.front();
            q.pop();
            if (cur == "123450") { return moves; }
            int zero = cur.find('0');
            for (int pos : graph[zero]) {
                string nxt = cur;
                swap(nxt[zero], nxt[pos]);
                if (seen.count(nxt) == 0) {
                    seen.insert(nxt);
                    q.push(nxt);
                }
            }
        }
    }

    return -1;
}

void test(const string& label, vector<vector<int>> board, int want) {
    cout << label << (slidingPuzzle(board) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("solved", {{1, 2, 3}, {4, 5, 0}}, 0);
    test("one-move", {{1, 2, 0}, {4, 5, 3}}, 1);
    test("odd-swap", {{2, 1, 3}, {4, 5, 0}}, -1);
    test("two-moves", {{1, 2, 3}, {0, 4, 5}}, 2);
}
