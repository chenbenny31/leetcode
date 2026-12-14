// LC 174 Dungeon Game (Hard) — backward DP
// moving right or down from the top-left to the bottom-right of a grid whose cells add
// or remove health, return the min starting health that stays >= 1
//
// clarify:
// health -> at least 1 everywhere, start and end cells included
// nothing on the way hurts -> 1
// empty grid -> not expected (LC: m, n >= 1)
// moves -> right or down only

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
#include <climits>

using std::cout;
using std::max;
using std::min;
using std::string;
using std::vector;

// core idea: from the end backwards, the health needed on entering each cell
// T: O(m*n), S: O(n)
int calculateMinimumHP(const vector<vector<int>>& dungeon) {
    int m = dungeon.size(), n = dungeon[0].size();
    // dp[j] = min health needed on entering column j of the current row (dp[n] is
    // a wall); dp[n-1] = 1 seeds the bottom-right cell with "need 1 after it"
    vector<int> dp(n + 1, INT_MAX);
    dp[n - 1] = 1;

    // backward, since a forward dp would have to trade current health against the dip
    for (int i = m - 1; i >= 0; i--) {
        for (int j = n - 1; j >= 0; j--) {
            int need = min(dp[j], dp[j + 1]) - dungeon[i][j];
            dp[j] = max(1, need);
        }
    }

    return dp[0];
}

void test(const string& label, const vector<vector<int>>& dungeon, int want) {
    cout << label << (calculateMinimumHP(dungeon) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("trap", {{-3}}, 4);
    test("heal", {{5}}, 1);
    test("two-by-two", {{1, -3}, {-2, 5}}, 2);
    test("corridor", {{-2, -3, 3}}, 6);
}
