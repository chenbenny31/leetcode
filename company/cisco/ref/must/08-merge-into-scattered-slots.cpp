// 08 · Merge Into Scattered Slots (Cisco new grad live 2026-05, LC 88 variant, Easy)
// a holds m sorted values and n empty slots; the slots can be anywhere, not only at
// the end. b holds n sorted values. Merge b into a in place so a is sorted.
//
// clarify:
// statement known from a one-line report -> this is the natural reading; confirm it
// how a slot is marked -> a value no real element uses (EMPTY here); LC 88 uses 0 + m
// real values of a -> sorted in their own order when the slots are skipped
// num of slots -> exactly b.size()
// extra space -> O(1), in place
// the report says it was written by hand -> dry-run one small example before "done"

#include <iostream>
#include <vector>
#include <string>
#include <climits>

using std::cout;
using std::string;
using std::vector;

const int EMPTY = INT_MIN;

// core idea: (1) pack the real values of a to the front, keeping their order: the slots
// are now at the end, which is LC 88; (2) merge from the back, largest first, so no
// value is overwritten before it is read
// T: O(m + n), S: O(1)
void mergeScattered(vector<int>& a, const vector<int>& b) {
    int total = a.size();
    // num of real values packed so far = next write idx
    int m = 0;
    for (int r = 0; r < total; r++) {
        if (a[r] != EMPTY) { a[m++] = a[r]; }
    }
    int i = m - 1;
    int j = (int)b.size() - 1;
    // next slot to fill, from the back
    int k = total - 1;
    while (j >= 0) {
        if (i >= 0 && a[i] > b[j]) {
            a[k--] = a[i--];
        } else {
            a[k--] = b[j--];
        }
    }
}

void test(const string& label, vector<int> a, const vector<int>& b,
          const vector<int>& want) {
    mergeScattered(a, b);
    cout << label << (a == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("slots-in-middle", {1, EMPTY, 3, EMPTY, 5}, {2, 4}, {1, 2, 3, 4, 5});
    test("slots-first", {EMPTY, EMPTY, 4, 6}, {1, 5}, {1, 4, 5, 6});
    test("all-slots", {EMPTY, EMPTY}, {1, 2}, {1, 2});
    test("no-slots", {1, 2}, {}, {1, 2});
}

// follow-up:
// 1. LC 88 itself -> skip step 1: the slots are already at the end and m is given
// 2. slot marker is 0 and 0 can be a real value -> need m, or a bool array of slots
// 3. why from the back -> a front merge overwrites values of a not read yet
// 4. a new array is allowed -> plain two-pointer merge from the front, O(m + n) space
// 5. merge k sorted arrays -> min-heap of (value, array idx, idx in array)
