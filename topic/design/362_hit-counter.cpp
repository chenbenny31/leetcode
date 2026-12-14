// LC 362 Design Hit Counter (Medium) — queue of timestamps
// hit(timestamp) records a hit; getHits(timestamp) counts hits in the past 300 seconds,
// i.e. in (timestamp - 300, timestamp]
//
// clarify:
// timestamps -> non-decreasing across both calls (LC)
// hit exactly 300 s old -> not counted
// many hits in one second -> all counted, one queue entry each
// getHits with no hits -> 0

#include <iostream>
#include <vector>
#include <string>
#include <queue>

using std::cout;
using std::queue;
using std::string;
using std::vector;

// core idea: queue of hit times; getHits pops the ones 300 s or older, then counts
// T: hit O(1), getHits O(1) amortized; S: O(hits not yet popped)
class HitCounter {
    queue<int> hits;   // timestamps of hits still in the window, oldest at front

    // drop hits that are 300 or more seconds old. T: O(1) amortized.
    void evict(int timestamp) {
        while (!hits.empty() && hits.front() <= timestamp - 300) { hits.pop(); }
    }

public:
    // T: O(1)
    void hit(int timestamp) {
        hits.push(timestamp);
    }

    // T: O(1) amortized
    int getHits(int timestamp) {
        evict(timestamp);
        return hits.size();
    }
};

// core idea: 300 (second, count) buckets reused circularly, bucket = timestamp % 300
// T: hit O(1), getHits O(300); S: O(300)
class HitCounterBuckets {
    vector<int> times;    // times[i] = the second that bucket i currently counts
    vector<int> counts;   // counts[i] = hits during second times[i]

public:
    HitCounterBuckets() : times(300, 0), counts(300, 0) {}

    void hit(int timestamp) {
        int i = timestamp % 300;
        // the bucket still holds an older second: reset it
        if (times[i] != timestamp) {
            times[i] = timestamp;
            counts[i] = 0;
        }

        counts[i]++;
    }

    int getHits(int timestamp) {
        int total = 0;
        for (int i = 0; i < 300; i++) {
            if (timestamp - times[i] < 300) { total += counts[i]; }
        }
        return total;
    }
};

void check(bool ok, const string& label) {
    cout << label << (ok ? " PASS\n" : " FAIL\n");
}

int main() {
    HitCounter c;
    c.hit(1);
    c.hit(1);
    c.hit(5);
    check(c.getHits(6) == 3, "same-second");
    check(c.getHits(300) == 3, "edge-300");
    check(c.getHits(301) == 1, "expire-ones");
    check(c.getHits(1000) == 0, "all-expired");
}

// follow-up:
// 1. many hits per second -> 300 reused second buckets, see HitCounterBuckets
