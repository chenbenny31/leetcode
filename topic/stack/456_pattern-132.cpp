// LC 456 132 Pattern (Medium) — right-to-left monotonic stack
// is there i < j < k with nums[i] < nums[k] < nums[j]?
//
// clarify:
// fewer than 3 elements -> false
// equal values -> do not count, both inequalities are strict
// INT_MIN values -> ok, the "none yet" mark is LLONG_MIN

#include <iostream>
#include <vector>
#include <string>
#include <climits>

using std::cout;
using std::string;
using std::vector;

// core idea: scan from the right, keep the largest "2"; anything below it is a "1"
// T: O(n), S: O(n)
bool find132pattern(const vector<int>& nums) {
    int n = nums.size();
    vector<int> stk;               // candidate "3"s, decreasing from bottom to top
    long long third = LLONG_MIN;   // largest "2" that has a bigger "3" before it

    for (int i = n - 1; i >= 0; i--) {
        if (nums[i] < third) { return true; }
        // each popped value has a bigger "3" to its left, so it is a valid "2"
        while (!stk.empty() && stk.back() < nums[i]) {
            third = stk.back();
            stk.pop_back();
        }

        stk.push_back(nums[i]);
    }

    return false;
}

void test(const string& label, const vector<int>& nums, bool want) {
    cout << label << (find132pattern(nums) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("basic", {1, 3, 2}, true);
    test("low-before-peak", {3, 5, 0, 4}, true);
    test("increasing", {1, 2, 3, 4}, false);
    test("equal-values", {2, 2, 2}, false);
}
