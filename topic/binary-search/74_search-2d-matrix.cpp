// LC 74 Search a 2D Matrix (Medium) — binary search over m * n cells
// is target in a matrix whose rows are sorted and each starts above the previous
// row's end? O(log(m * n))
//
// clarify:
// empty matrix -> assumed m, n >= 1
// target outside the value range -> false
// overflow -> assumed m * n fits int

#include <iostream>
#include <vector>
#include <string>

using std::cout;
using std::string;
using std::vector;

// core idea: the rows chain into one sorted array; cell k is (k / n, k % n)
// T: O(log(m * n)), S: O(1)
bool searchMatrix(const vector<vector<int>>& matrix, int target) {
    int m = matrix.size();
    int n = matrix[0].size();
    int lo = 0;
    int hi = m * n;

    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (matrix[mid / n][mid % n] < target) {
            lo = mid + 1;
        } else {
            hi = mid;
        }
    }

    return lo < m * n && matrix[lo / n][lo % n] == target;
}

void test(const string& label, const vector<vector<int>>& matrix, int target, bool want) {
    cout << label << (searchMatrix(matrix, target) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("middle", {{1, 3, 5}, {7, 9, 11}}, 9, true);
    test("last-cell", {{1, 3, 5}, {7, 9, 11}}, 11, true);
    test("gap-between-rows", {{1, 3, 5}, {7, 9, 11}}, 6, false);
    test("single-cell", {{4}}, 5, false);
}
