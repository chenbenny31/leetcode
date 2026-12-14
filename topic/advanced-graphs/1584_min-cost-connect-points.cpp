// LC 1584 Min Cost to Connect All Points (Medium) — Prim, O(n^2) array form
// connect all points with min total Manhattan cost, so that exactly one simple path
// joins any two (a minimum spanning tree)
//
// clarify:
// single point -> 0
// empty input -> assumed n >= 1
// dup points -> joined by a 0-cost edge
// overflow -> total assumed to fit int under the LC limits

#include <iostream>
#include <vector>
#include <string>
#include <climits>
#include <cstdlib>
#include <algorithm>

using std::cout;
using std::string;
using std::vector;
using std::abs;
using std::min;

// core idea: Prim on the complete graph: n times, add the point cheapest to attach
// T: O(n^2), S: O(n)
int minCostConnectPoints(vector<vector<int>>& points) {
    int n = points.size();
    vector<int> best(n, INT_MAX);      // best[i] = cheapest edge from i into the tree
    vector<bool> inTree(n, false);
    best[0] = 0;
    int total = 0;

    // dense graph: scanning an array beats a heap
    for (int round = 0; round < n; round++) {
        int cur = -1;
        for (int i = 0; i < n; i++) {
            if (!inTree[i] && (cur == -1 || best[i] < best[cur])) { cur = i; }
        }

        inTree[cur] = true;
        total += best[cur];
        for (int i = 0; i < n; i++) {
            if (inTree[i]) { continue; }
            int dx = abs(points[cur][0] - points[i][0]);
            int dy = abs(points[cur][1] - points[i][1]);
            best[i] = min(best[i], dx + dy);
        }
    }

    return total;
}

void test(const string& label, vector<vector<int>> points, int want) {
    cout << label << (minCostConnectPoints(points) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("line", {{0, 0}, {1, 0}, {3, 0}}, 3);
    test("square", {{0, 0}, {0, 2}, {2, 0}, {2, 2}}, 6);
    test("negative-coords", {{-1, -1}, {1, 1}, {0, 0}}, 4);
    test("single", {{5, 5}}, 0);
}
