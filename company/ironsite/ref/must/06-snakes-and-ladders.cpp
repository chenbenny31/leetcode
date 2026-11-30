// 06 · Snakes and Ladders (game-style DSA, Medium) — LC 909, BFS over squares
// n x n board; squares 1..n*n run boustrophedon from the bottom-left (the bottom row
// left to right, the row above right to left, ...). board[r][c] = -1, or the square a
// snake or ladder there sends you to. From square s roll 1..6 and land on s + roll; a
// snake or ladder there must be taken (only that one, no chaining). Return the min
// num of rolls to reach square n*n, or -1
//
// clarify:
// start -> square 1, which has no snake or ladder
// chaining -> no: after one snake or ladder the move ends
// past n*n -> a roll beyond the last square is not allowed
// unreachable -> -1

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

// row and column of square s (1-based)
pair<int, int> cellOf(int s, int n) {
    int idx = s - 1;
    // rows counted from the bottom; odd ones run right to left
    int fromBottom = idx / n;
    int r = n - 1 - fromBottom;
    int c = idx % n;
    if (fromBottom % 2 == 1) { c = n - 1 - c; }
    return {r, c};
}

// core idea: squares are nodes, each roll an edge; BFS gives the fewest rolls. Take the
// snake or ladder at the landing square before checking seen
// T: O(n^2 * 6), S: O(n^2)
int snakesAndLadders(const vector<vector<int>>& board) {
    int n = board.size();
    int target = n * n;
    // dist[s] = min rolls to stand on square s, -1 = not reached yet
    vector<int> dist(target + 1, -1);
    dist[1] = 0;
    queue<int> q;
    q.push(1);
    while (!q.empty()) {
        int cur = q.front();
        q.pop();
        if (cur == target) { return dist[cur]; }
        for (int roll = 1; roll <= 6 && cur + roll <= target; roll++) {
            int nxt = cur + roll;
            auto [r, c] = cellOf(nxt, n);
            if (board[r][c] != -1) { nxt = board[r][c]; }
            if (dist[nxt] != -1) { continue; }
            dist[nxt] = dist[cur] + 1;
            q.push(nxt);
        }
    }
    return -1;
}

void test(const string& label, const vector<vector<int>>& board, int want) {
    cout << label << (snakesAndLadders(board) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("one-square", {{-1}}, 0);
    test("one-roll", {{-1, -1}, {-1, -1}}, 1);
    test("plain-3x3", {{-1, -1, -1}, {-1, -1, -1}, {-1, -1, -1}}, 2);
    test("ladder", {{-1, -1, -1}, {-1, -1, -1}, {-1, 9, -1}}, 1);
    test("odd-row-reversed", {{-1, -1, -1}, {-1, -1, 9}, {-1, -1, -1}}, 1);
    test("no-chaining", {{1, 9, -1}, {1, 1, 1}, {-1, 8, 1}}, 2);
    test("unreachable", {{1, -1, -1}, {1, 1, 1}, {-1, 1, 1}}, -1);
}

// follow-up:
// 1. the path of squares -> parent[nxt] = cur, walk back from n*n
// 2. chained ladders allowed -> follow board until it is -1 (guard against a loop)
// 3. expected rolls with a fair die -> DP / Markov chain instead of BFS
// 4. a k-sided die -> roll from 1 to k
