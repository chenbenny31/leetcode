// LC 645 Set Mismatch (Easy) — mark seen values by sign
// nums should hold 1..n, but one value was overwritten by a copy of another
// return {the value that appears twice, the value that is missing}
//
// clarify:
// exactly one dup and one missing -> yes
// sorted input? -> no
// may modify input? -> yes; the function works on its own copy here

#include <iostream>
#include <vector>
#include <string>
#include <cstdlib>

using std::cout;
using std::string;
using std::vector;
using std::abs;

// core idea: value v negates idx v - 1; second visit = dup, idx left positive = missing
// T: O(n), S: O(1)
vector<int> findErrorNums(vector<int> nums) {
    int n = nums.size();
    int twice = 0;
    for (int i = 0; i < n; i++) {
        int value = abs(nums[i]);
        if (nums[value - 1] < 0) {
            twice = value;
        } else {
            nums[value - 1] = -nums[value - 1];
        }
    }
    int missing = 0;
    for (int i = 0; i < n; i++) {
        if (nums[i] > 0) { missing = i + 1; }
    }
    return {twice, missing};
}

void test(const string& label, const vector<int>& nums, const vector<int>& want) {
    cout << label << (findErrorNums(nums) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("middle", {1, 2, 2, 4}, {2, 3});
    test("missing-first", {3, 2, 3}, {3, 1});
    test("missing-last", {1, 1}, {1, 2});
    return 0;
}
