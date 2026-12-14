// LC 503 Next Greater Element II (Medium) — monotonic stack over two passes
// for each element of the circular array nums, return the first greater value after it,
// wrapping around, or -1
//
// clarify:
// empty nums -> return {}
// equal values -> not greater
// the max element -> -1

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: walk the array twice (idx mod n) with a decreasing stack of indices
// T: O(n), S: O(n)
vector<int> nextGreaterElements(const vector<int>& nums) {
    int n = nums.size();
    vector<int> res(n, -1);
    vector<int> stk;   // indices still waiting, values decreasing bottom to top

    for (int i = 0; i < 2 * n; i++) {
        int x = nums[i % n];
        while (!stk.empty() && nums[stk.back()] < x) {
            res[stk.back()] = x;
            stk.pop_back();
        }

        // the second pass only resolves what is left
        if (i < n) { stk.push_back(i); }
    }

    return res;
}

void test(const string& label, const vector<int>& nums, const vector<int>& want) {
    cout << label << (nextGreaterElements(nums) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("wrap-around", {2, 1, 3, 1}, {3, 3, -1, 2});
    test("equal-values", {5, 5}, {-1, -1});
    test("single", {7}, {-1});
    test("empty", {}, {});
}
