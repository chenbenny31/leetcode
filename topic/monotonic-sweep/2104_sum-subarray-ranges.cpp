// LC 2104 Sum of Subarray Ranges (Medium) — monotonic stack
// sum of (max - min) over all contiguous subarrays
//
// clarify:
// equal values -> each subarray's min is counted once (>= pops)
// overflow -> the sums are long long
// negative values -> fine; the maxes are the mins of -nums
// single element -> 0

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: arr[mid] is the min of (mid - left) * (right - mid) subarrays
// T: O(n), S: O(n)
long long sumOfMins(const vector<int>& arr) {
    int n = arr.size();
    vector<int> stk;   // idxs with strictly increasing values
    long long sum = 0;

    // left = prev smaller, right = next smaller-or-equal, so ties count once
    for (int i = 0; i <= n; i++) {
        // i == n flushes the stack
        while (!stk.empty() && (i == n || arr[stk.back()] >= arr[i])) {
            int mid = stk.back();
            stk.pop_back();
            int left = stk.empty() ? -1 : stk.back();
            sum += 1LL * arr[mid] * (mid - left) * (i - mid);
        }

        stk.push_back(i);
    }

    return sum;
}

// core idea: sum of ranges = sum of maxes - sum of mins
// T: O(n), S: O(n)
long long subArrayRanges(const vector<int>& nums) {
    vector<int> neg;
    for (int x : nums) { neg.push_back(-x); }
    return -sumOfMins(neg) - sumOfMins(nums);
}

void test(const string& label, const vector<int>& nums, long long want) {
    cout << label << (subArrayRanges(nums) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("single", {5}, 0);
    test("equal", {2, 2, 2}, 0);
    test("negatives", {-1, 3, -2}, 14);
    test("increasing", {1, 2, 3}, 1 + 1 + 2);
}
