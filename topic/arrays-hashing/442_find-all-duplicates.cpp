// LC 442 Find All Duplicates in an Array (Medium) — mark seen values by sign
// n values in 1..n, each appears once or twice; return those that appear twice
//
// clarify:
// extra space -> O(1) besides the output
// may modify input? -> yes; the function works on its own copy here
// output order -> order of the second occurrence

#include <iostream>
#include <vector>
#include <string>
#include <cstdlib>

using std::cout;
using std::string;
using std::vector;
using std::abs;

// core idea: value v flips the sign at idx v - 1; already negative = v seen before
// T: O(n), S: O(1) — besides the output
vector<int> findDuplicates(vector<int> nums) {
    vector<int> result;
    int n = nums.size();
    for (int i = 0; i < n; i++) {
        // abs: this slot may already carry another value's mark
        int value = abs(nums[i]);
        if (nums[value - 1] < 0) {
            result.push_back(value);
        } else {
            nums[value - 1] = -nums[value - 1];
        }
    }
    return result;
}

void test(const string& label, const vector<int>& nums, const vector<int>& want) {
    cout << label << (findDuplicates(nums) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("two-dups", {4, 3, 2, 1, 2, 3}, {2, 3});
    test("no-dups", {2, 1, 3}, {});
    test("single", {1}, {});
    return 0;
}
