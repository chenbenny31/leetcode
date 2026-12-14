// LC 217 Contains Duplicate (Easy) — hash set of seen values
// return true if any value appears at least twice in nums
//
// clarify:
// empty or single element -> false
// negative values -> ok, set keys
// may modify input? -> not needed; sorting would give O(1) extra space

#include <iostream>
#include <vector>
#include <string>
#include <unordered_set>

using std::cout;
using std::string;
using std::vector;
using std::unordered_set;

// core idea: the first value already in the set is a duplicate
// T: O(n), S: O(n)
bool containsDuplicate(const vector<int>& nums) {
    // values read so far
    unordered_set<int> seen;
    for (int num : nums) {
        if (seen.count(num)) { return true; }
        seen.insert(num);
    }
    return false;
}

void test(const string& label, const vector<int>& nums, bool want) {
    cout << label << (containsDuplicate(nums) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("dup", {3, 1, 3}, true);
    test("distinct", {1, 2, 3}, false);
    test("negative-dup", {-4, 0, -4}, true);
    test("empty", {}, false);
    return 0;
}
