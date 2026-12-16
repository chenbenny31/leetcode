# 20 · Log Aggregator with a Bounded Buffer (Cloudflare question bank, PracHub, Medium)
# Logs from edge data centers go into a buffer of buffer_capacity logs. collect()
# returns False and counts a drop when the buffer is full (backpressure). flush()
# moves every buffered log to permanent storage and returns how many moved. Queries
# and severity counts see storage only, never the buffer. Query results are messages
# in insertion order (not timestamp order). get_stats() = [accepted, flushed, dropped].
#
# clarify:
# timestamps out of order -> yes; time-range results still follow insertion order
# a dropped log retried after a flush -> accepted then, counted once as accepted
# flush only when the client calls it -> yes, no auto-flush
# results are new lists -> yes, callers can't change internal state

SEVERITIES = ["INFO", "WARN", "ERROR"]


# core idea: buffer list + storage list; source / severity indexes built at flush time
# T: collect O(1), flush O(buffered), query by source / severity O(matches),
#    query by time O(stored); S: O(stored)
class LogAggregator:
    def __init__(self, buffer_capacity):
        self.capacity = buffer_capacity
        # buffer = (timestamp, source, severity, message) not flushed yet
        self.buffer = []
        # storage = flushed records in insertion order
        self.storage = []
        # by_source[source] / by_severity[severity] = storage indexes, in order
        self.by_source = {}
        self.by_severity = {}
        self.accepted = 0
        self.flushed = 0
        self.dropped = 0

    def collect(self, timestamp, source, severity, message):
        if len(self.buffer) == self.capacity:
            self.dropped += 1
            return False
        self.buffer.append((timestamp, source, severity, message))
        self.accepted += 1
        return True

    def flush(self):
        moved = len(self.buffer)
        for record in self.buffer:
            idx = len(self.storage)
            self.storage.append(record)
            if record[1] not in self.by_source:
                self.by_source[record[1]] = []
            self.by_source[record[1]].append(idx)
            if record[2] not in self.by_severity:
                self.by_severity[record[2]] = []
            self.by_severity[record[2]].append(idx)
        self.buffer = []
        self.flushed += moved
        return moved

    def query_by_source(self, source):
        out = []
        for idx in self.by_source.get(source, []):
            out.append(self.storage[idx][3])
        return out

    def query_by_severity(self, severity):
        out = []
        for idx in self.by_severity.get(severity, []):
            out.append(self.storage[idx][3])
        return out

    def query_by_time_range(self, start, end):
        out = []
        for record in self.storage:
            if start <= record[0] <= end:
                out.append(record[3])
        return out

    def get_buffer_size(self):
        return len(self.buffer)

    def get_storage_size(self):
        return len(self.storage)

    def get_stats(self):
        return [self.accepted, self.flushed, self.dropped]

    def get_severity_counts(self):
        out = []
        for level in SEVERITIES:
            out.append(len(self.by_severity.get(level, [])))
        return out


def check(label, ok):
    print(label, "PASS" if ok else "FAIL")


def main():
    agg = LogAggregator(3)
    agg.collect(10, "sjc", "INFO", "a")
    agg.collect(5, "lhr", "WARN", "b")
    agg.collect(20, "sjc", "ERROR", "c")
    check("full-rejects", agg.collect(30, "sjc", "INFO", "d") is False)
    check("buffer-not-queryable", agg.query_by_source("sjc") == [])
    check("flush-count", agg.flush() == 3)
    check("retry-after-flush", agg.collect(30, "sjc", "INFO", "d") is True)
    check("by-source", agg.query_by_source("sjc") == ["a", "c"])
    check("by-severity", agg.query_by_severity("ERROR") == ["c"])
    check("time-insertion-order", agg.query_by_time_range(0, 15) == ["a", "b"])
    check("stats", agg.get_stats() == [4, 3, 1])
    check("counts-storage-only", agg.get_severity_counts() == [1, 1, 1])
    check("sizes", agg.get_storage_size() == 3 and agg.get_buffer_size() == 1)


main()

# follow-up (PracHub lists these):
# 1. thread-safe collect + background flush -> swap the buffer under a lock, write outside
# 2. hot time queries -> sorted (timestamp, idx) list + bisect, then sort hits by idx
# 3. better backpressure -> block with timeout, retry-after, per-source quota
# 4. combined filters -> intersect the two index lists (both sorted by idx)
