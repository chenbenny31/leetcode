// LC 1046 Last Stone Weight (Easy) — max-heap
// smash the two heaviest stones until at most one is left (equal ones both go, else the
// difference stays); return its weight
//
// clarify:
// no stone left -> return 0
// one stone -> its weight
// input -> copied into the heap, stones is not changed

#include <iostream>
#include <vector>
#include <string>
#include <queue>

using std::cout;
using std::string;
using std::vector;
using std::priority_queue;

// core idea: a max-heap gives the two heaviest stones each round
// T: O(n log n), S: O(n)
int lastStoneWeight(vector<int>& stones) {
    priority_queue<int> heap(stones.begin(), stones.end());   // remaining stones

    while (heap.size() > 1) {
        int y = heap.top();
        heap.pop();
        int x = heap.top();
        heap.pop();
        if (y != x) { heap.push(y - x); }
    }

    return heap.empty() ? 0 : heap.top();
}

void test(const string& label, vector<int> stones, int want) {
    cout << label << (lastStoneWeight(stones) == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("one-left", {5, 3, 1}, 1);
    test("all-cancel", {4, 4, 2, 2}, 0);
    test("single", {7}, 7);
    test("remainder", {9, 2, 1}, 6);
}
