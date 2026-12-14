// LC 347 Top K Frequent Elements (Medium) — count map + size-k min-heap
// return the k most frequent values of nums, any order
//
// clarify:
// k range -> k <= num of distinct values
// ties at k-th place -> assume answer unique
// output order -> any
// negative values -> ok, map keys

#include <iostream>
#include <vector>
#include <string>
#include <unordered_map>
#include <queue>
#include <functional>
#include <algorithm>

using std::cout;
using std::string;
using std::vector;
using std::pair;
using std::unordered_map;
using std::priority_queue;
using std::greater;
using std::sort;

// core idea: keep k best (cnt, value) in a min-heap; top = weakest kept, leaves at k + 1
// T: O(n log k), S: O(n)
vector<int> topKFrequent(const vector<int>& nums, int k) {
    // value -> cnt
    unordered_map<int, int> count;
    for (int num : nums) { count[num]++; }
    // (cnt, value), smallest cnt on top, at most k pairs
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> heap;
    for (const auto& [value, freq] : count) {
        heap.push({freq, value});
        if ((int)heap.size() > k) { heap.pop(); }
    }
    vector<int> result;
    while (!heap.empty()) {
        result.push_back(heap.top().second);
        heap.pop();
    }
    return result;
}

void test(const string& label, const vector<int>& nums, int k, vector<int> want) {
    vector<int> got = topKFrequent(nums, k);
    sort(got.begin(), got.end());
    sort(want.begin(), want.end());
    cout << label << (got == want ? " PASS\n" : " FAIL\n");
}

int main() {
    test("two-winners", {5, 5, 5, 7, 7, 9}, 2, {5, 7});
    test("k-equals-distinct", {4, 6, 4}, 2, {4, 6});
    test("negative-values", {-3, -3, 8}, 1, {-3});
    test("single", {2}, 1, {2});
    return 0;
}

// follow-up:
// 1. O(n) worst case -> buckets[cnt] holds values; read from n down until k taken
// 2. stream of adds, query any time -> set of (-cnt, value); erase old key first
// 3. file too big for memory -> hash-partition into shards, top k each, merge
