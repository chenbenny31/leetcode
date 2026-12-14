// LC 862 Shortest Subarray with Sum at Least K (Hard) — mono deque
// len of the shortest non-empty subarray with sum >= k, or -1
//
// clarify:
// negative values -> allowed, so a plain sliding window fails
// no subarray reaches k -> -1
// k >= 1 assumed (given)
// overflow -> prefix sums are long long

#include <iostream>
#include <vector>
#include <string>
#include <deque>
#include <algorithm>
#include <climits>

using std::cout;
using std::deque;
using std::min;
using std::string;
using std::vector;

// core idea: prefix sums + deque of starts with rising sums; pop front once it works
// T: O(n), S: O(n)
int shortestSubarray(const vector<int>& nums, int k) {
    int n = nums.size();
    vector<long long> pre(n + 1, 0);   // pre[i] = sum of nums[0..i-1]
    for (int i = 0; i < n; i++) { pre[i + 1] = pre[i] + nums[i]; }
    deque<int> starts;   // idxs into pre with increasing pre values
    int best = INT_MAX;

    for (int i = 0; i <= n; i++) {
        // front works for i; any later end is longer with it, so it is done after this
        while (!starts.empty() && pre[i] - pre[starts.front()] >= k) {
            best = min(best, i - starts.front());
            starts.pop_front();
        }

        // a start with pre >= pre[i] is older and never better than i
        while (!starts.empty() && pre[starts.back()] >= pre[i]) { starts.pop_back(); }
        starts.push_back(i);
    }

    if (best == INT_MAX) { return -1; }
    return best;
}

void test(const string& label, const vector<int>& nums, int k, int want) {
    cout << label << (shortestSubarray(nums, k) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("negative-inside", {2, -1, 2}, 3, 3);
    test("negative-reset", {84, -37, 32, 40, 95}, 167, 3);
    test("single", {1, 5, 2}, 5, 1);
    test("impossible", {1, -1, 1}, 3, -1);
}
