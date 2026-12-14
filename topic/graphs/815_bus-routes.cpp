// LC 815 Bus Routes (Hard) — BFS over buses
// each bus i loops through routes[i] forever; fewest buses to ride from stop `source`
// to stop `target`, or -1 if impossible
//
// clarify:
// source = target -> 0, no bus needed
// source != target and one of them on no route -> -1
// answer -> number of buses, not stops
// stop ids -> sparse, up to 1e6 (LC), hence hash maps

#include <iostream>
#include <vector>
#include <string>
#include <queue>
#include <unordered_map>
#include <unordered_set>

using std::cout;
using std::string;
using std::vector;
using std::queue;
using std::unordered_map;
using std::unordered_set;

// core idea: buses are the nodes, a shared stop is an edge; scan each stop once
// T: O(N), S: O(N) for N = total stops over all routes
int numBusesToDestination(const vector<vector<int>>& routes, int source, int target) {
    if (source == target) { return 0; }
    int n = routes.size();
    unordered_map<int, vector<int>> stopBuses;   // stop -> buses that visit it

    for (int b = 0; b < n; b++) {
        for (int stop : routes[b]) { stopBuses[stop].push_back(b); }
    }

    vector<int> rides(n, 0);   // rides[b] = buses taken, b included; 0 = not boarded
    queue<int> q;              // boarded buses whose stops are not scanned yet
    unordered_set<int> seenStops;   // stops whose buses are already boarded
    for (int b : stopBuses[source]) {
        rides[b] = 1;
        q.push(b);
    }

    while (!q.empty()) {
        int cur = q.front();
        q.pop();
        for (int stop : routes[cur]) {
            if (stop == target) { return rides[cur]; }
            if (seenStops.count(stop)) { continue; }
            seenStops.insert(stop);
            for (int nxt : stopBuses[stop]) {
                if (rides[nxt] != 0) { continue; }
                rides[nxt] = rides[cur] + 1;
                q.push(nxt);
            }
        }
    }

    return -1;
}

void test(const string& label, const vector<vector<int>>& routes, int source, int target,
          int want) {
    cout << label << (numBusesToDestination(routes, source, target) == want ? " PASS\n"
                                                                            : " FAIL\n");
}

int main() {
    test("same-stop", {{1, 2}}, 1, 1, 0);
    test("direct-shortcut", {{1, 2}, {2, 3}, {1, 3}}, 1, 3, 1);
    test("transfer", {{1, 2}, {2, 3}}, 1, 3, 2);
    test("unreachable", {{1, 2}, {3, 4}}, 1, 4, -1);
}
