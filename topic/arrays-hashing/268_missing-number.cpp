// LC 268 Missing Number (Easy) — XOR of all idx and values
// nums holds n distinct values from 0..n; return the one value of 0..n that is absent
//
// clarify:
// values distinct and in range -> yes
// missing value can be 0 or n -> ok, same code
// extra space -> O(1)
// sum formula instead? -> works, but n * (n + 1) / 2 can overflow int

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: every present value cancels its idx under XOR; the missing one is left
// T: O(n), S: O(1)
int missingNumber(const vector<int>& nums) {
    int n = nums.size();
    // start with n, the one value of 0..n that is not an idx
    int missing = n;
    for (int i = 0; i < n; i++) {
        missing ^= i ^ nums[i];
    }
    return missing;
}

void test(const string& label, const vector<int>& nums, int want) {
    cout << label << (missingNumber(nums) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("middle", {3, 0, 1}, 2);
    test("missing-zero", {2, 1}, 0);
    test("missing-n", {0, 1}, 2);
    return 0;
}
