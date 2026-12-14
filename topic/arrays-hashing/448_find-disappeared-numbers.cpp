// LC 448 Find All Numbers Disappeared in an Array (Easy) — sign marking
// nums has n values in [1, n]; return every value in [1, n] that does not appear,
// in O(n) time and O(1) extra space
//
// clarify:
// may nums change -> yes, signs are flipped and not restored
// dup values -> the slot is negated only once
// output order -> ascending
// nothing missing -> {}

#include <iostream>
#include <vector>
#include <string>
#include <cstdlib>

using std::cout;
using std::string;
using std::vector;
using std::abs;

// core idea: negate nums[v - 1] to mark v seen; positive slots are the missing values
// T: O(n), S: O(1) besides the output
vector<int> findDisappearedNumbers(vector<int>& nums) {
    int n = nums.size();

    for (int i = 0; i < n; i++) {
        int v = abs(nums[i]);
        // negate only once, so a repeated v keeps the slot negative
        if (nums[v - 1] > 0) { nums[v - 1] = -nums[v - 1]; }
    }

    vector<int> missing;   // values never seen, ascending
    for (int i = 0; i < n; i++) {
        if (nums[i] > 0) { missing.push_back(i + 1); }
    }

    return missing;
}

void test(const string& label, vector<int> nums, const vector<int>& want) {
    cout << label << (findDisappearedNumbers(nums) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("lc ex1", {4, 3, 2, 7, 8, 2, 3, 1}, {5, 6});
    test("duplicate", {1, 1}, {2});
}
