// LC 189 Rotate Array (Medium) — three reversals
// rotate nums to the right by k steps in place
//
// clarify:
// k > n -> taken mod n
// empty nums -> nothing to do
// k = 0 -> unchanged
// negative k -> assumed not to happen

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>

using std::cout;
using std::string;
using std::vector;
using std::reverse;

// core idea: reverse all, then reverse the first k and the rest
// T: O(n), S: O(1)
void rotate(vector<int>& nums, int k) {
    int n = nums.size();
    if (n == 0) { return; }
    k %= n;   // rotating by n is a no-op
    reverse(nums.begin(), nums.end());
    reverse(nums.begin(), nums.begin() + k);
    reverse(nums.begin() + k, nums.end());
}

void test(const string& label, vector<int> nums, int k, const vector<int>& want) {
    rotate(nums, k);
    cout << label << (nums == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("lc ex1", {1, 2, 3, 4, 5, 6, 7}, 3, {5, 6, 7, 1, 2, 3, 4});
    test("k > n", {1, 2}, 3, {2, 1});
    test("k = 0", {1, 2, 3}, 0, {1, 2, 3});
}
