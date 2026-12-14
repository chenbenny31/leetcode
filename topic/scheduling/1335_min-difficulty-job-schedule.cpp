// LC 1335 Minimum Difficulty of a Job Schedule (Hard) — partition DP
// split the jobs, in order, into d non-empty days; a day costs its hardest job; return
// the smallest total cost
//
// clarify:
// fewer jobs than days -> return -1
// job order -> fixed, each day is a contiguous block
// d -> assumed >= 1
// overflow -> inf = INT_MAX / 2, so adding one job's difficulty cannot overflow

#include <iostream>
#include <string>
#include <vector>
#include <climits>
#include <algorithm>

using std::cout;
using std::string;
using std::vector;
using std::max;
using std::min;

// core idea: the last day takes jobs j..i-1; track its hardest job as j walks left
// T: O(d*n^2), S: O(d*n)
int minDifficulty(vector<int>& jobDifficulty, int d) {
    int n = jobDifficulty.size();
    if (n < d) { return -1; }
    int inf = INT_MAX / 2;
    // dp[k][i] = min total cost of the first i jobs spread over exactly k days
    vector<vector<int>> dp(d + 1, vector<int>(n + 1, inf));
    dp[0][0] = 0;

    for (int k = 1; k <= d; k++) {
        for (int i = k; i <= n; i++) {
            int hardest = 0;
            for (int j = i - 1; j >= k - 1; j--) {
                hardest = max(hardest, jobDifficulty[j]);
                dp[k][i] = min(dp[k][i], dp[k - 1][j] + hardest);
            }
        }
    }

    return dp[d][n];
}

void test(const string& label, vector<int> jobDifficulty, int d, int want) {
    cout << label << (minDifficulty(jobDifficulty, d) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("split", {1, 9, 2}, 2, 10);
    test("one-per-day", {3, 1, 2}, 3, 6);
    test("one-day", {2, 7, 4}, 1, 7);
    test("too-few-jobs", {5}, 2, -1);
}
