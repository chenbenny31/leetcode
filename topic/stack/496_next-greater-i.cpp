// LC 496 Next Greater Element I (Easy) — monotonic stack + hash map
// for each x in nums1, return the first greater value right of x in nums2, or -1
//
// clarify:
// nums2 values -> assumed distinct, the map is keyed by value
// nothing greater to the right -> -1
// empty nums1 -> return {}
// output order -> same as nums1

#include <iostream>
#include <vector>
#include <string>
#include <unordered_map>

using std::cout;
using std::string;
using std::vector;
using std::unordered_map;

// core idea: decreasing stack over nums2 maps each value to its next greater; look up
// T: O(n1 + n2), S: O(n2)
vector<int> nextGreaterElement(const vector<int>& nums1, const vector<int>& nums2) {
    unordered_map<int, int> greater;   // value of nums2 -> its next greater value
    vector<int> stk;                   // values still waiting, decreasing bottom to top

    for (int x : nums2) {
        while (!stk.empty() && stk.back() < x) {
            greater[stk.back()] = x;
            stk.pop_back();
        }
        stk.push_back(x);
    }

    vector<int> res;
    for (int x : nums1) {
        auto it = greater.find(x);
        if (it == greater.end()) {
            res.push_back(-1);
        } else {
            res.push_back(it->second);
        }
    }

    return res;
}

void test(const string& label, const vector<int>& nums1, const vector<int>& nums2,
          const vector<int>& want) {
    cout << label << (nextGreaterElement(nums1, nums2) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("found-and-last", {2, 4}, {1, 2, 3, 4}, {3, -1});
    test("same-greater", {3, 1}, {3, 1, 4}, {4, 4});
    test("decreasing", {4, 3}, {4, 3, 2}, {-1, -1});
    test("empty-query", {}, {1}, {});
}
