// LC 547 Number of Provinces (Medium) — DFS on the adjacency matrix
// count the groups of cities that are directly or indirectly connected, given the
// isConnected matrix
//
// clarify:
// matrix -> n x n, symmetric, diagonal 1
// indirect link -> same province
// recursion depth -> at most n (LC: n <= 200)

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// marks every city connected to cur
// T: O(V^2) over all calls, S: O(V)
void dfs(const vector<vector<int>>& isConnected, vector<bool>& seen, int cur) {
    int n = isConnected.size();
    seen[cur] = true;
    for (int nxt = 0; nxt < n; nxt++) {
        if (isConnected[cur][nxt] == 1 && !seen[nxt]) { dfs(isConnected, seen, nxt); }
    }
}

// core idea: each unvisited city starts a province; DFS marks its whole group
// T: O(V^2) for the matrix, S: O(V)
int findCircleNum(const vector<vector<int>>& isConnected) {
    int n = isConnected.size();
    vector<bool> seen(n, false);   // seen[c] = c already counted in a province
    int provinces = 0;

    for (int c = 0; c < n; c++) {
        if (seen[c]) { continue; }
        provinces++;
        dfs(isConnected, seen, c);
    }

    return provinces;
}

void test(const string& label, const vector<vector<int>>& isConnected, int want) {
    cout << label << (findCircleNum(isConnected) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("isolated", {{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}, 3);
    test("indirect", {{1, 1, 0}, {1, 1, 1}, {0, 1, 1}}, 1);
    test("pair-and-loner", {{1, 1, 0}, {1, 1, 0}, {0, 0, 1}}, 2);
}
