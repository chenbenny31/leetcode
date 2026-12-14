// LC 933 Number of Recent Calls (Easy) — sliding window queue
// ping(t) records a request at millisecond t and returns how many requests fall in
// [t - 3000, t]
//
// clarify:
// t order -> strictly increasing (LC)
// window -> both ends inclusive, t - 3000 still counts
// first ping -> 1

#include <iostream>
#include <string>
#include <queue>

using std::cout;
using std::queue;
using std::string;

// core idea: queue of ping times; pop the ones older than t - 3000
// T: O(1) amortized per ping, S: O(pings in the window)
class RecentCounter {
    queue<int> calls;   // times of requests still in the window, oldest at front

public:
    // T: O(1) amortized
    int ping(int t) {
        calls.push(t);
        while (calls.front() < t - 3000) { calls.pop(); }
        return calls.size();
    }
};

void check(bool ok, const string& label) {
    cout << label << (ok ? " PASS\n" : " FAIL\n");
}

int main() {
    RecentCounter r;
    check(r.ping(1) == 1, "first");
    check(r.ping(3001) == 2, "edge-inclusive");
    check(r.ping(3002) == 2, "oldest-expires");
    check(r.ping(10000) == 1, "all-expire");
}
