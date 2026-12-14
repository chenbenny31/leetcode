// LC 907 Sum of Subarray Minimums (Medium) — monotonic stack
// sum of min over all contiguous subarrays, mod 1e9 + 7
//
// clarify:
// equal values -> each subarray is counted once (>= pops)
// values -> positive (given), so the end sentinel 0 flushes the stack
// overflow -> each term is long long before the mod
// empty input -> 0

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: arr[mid] is the min of (mid - left) * (right - mid) subarrays
// T: O(n), S: O(n)
int sumSubarrayMins(const vector<int>& arr) {
    const int MOD = 1000000007;
    int n = arr.size();
    vector<int> stk;   // idxs with strictly increasing values
    long long sum = 0;

    // left = prev smaller, right = next smaller-or-equal; one pass finds both
    for (int i = 0; i <= n; i++) {
        // i == n flushes the stack; values are positive so 0 is below all of them
        int cur = i < n ? arr[i] : 0;
        while (!stk.empty() && arr[stk.back()] >= cur) {
            int mid = stk.back();
            stk.pop_back();
            int left = stk.empty() ? -1 : stk.back();
            sum = (sum + 1LL * arr[mid] * (mid - left) * (i - mid)) % MOD;
        }

        stk.push_back(i);
    }

    return sum;
}

void test(const string& label, const vector<int>& arr, int want) {
    cout << label << (sumSubarrayMins(arr) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("single", {7}, 7);
    test("duplicates", {2, 2, 2}, 2 * 6);
    test("mixed", {3, 1, 2}, 3 + 1 + 2 + 1 + 1 + 1);
    test("modulo", vector<int>(30000, 30000), 449905500);
}
