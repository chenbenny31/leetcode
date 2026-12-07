# 05 · Requests per Domain From a Log (Cloudflare, reported, Easy) — parse, count, sort
# each log line is "timestamp method url status". Count the requests per domain (the
# host of the url) and return "domain count" lines, most requests first, ties by domain
# (statement reconstructed from a one-line report; ask for the real line format)
#
# clarify:
# domain -> the host: after "://", up to the first '/', ':' or '?'
# case -> hosts compare case-insensitively: lowercase them
# a line with too few fields -> skipped
# order of the output -> count descending, then domain ascending

import heapq
import sys
from collections import Counter, deque


# host of a url: "https://A.com:8080/x?y" -> "a.com"
def host_of(url):
    start = url.find("://")
    if start != -1:
        url = url[start + 3:]
    end = len(url)
    for idx in range(len(url)):
        if url[idx] in "/:?":
            end = idx
            break
    return url[:end].lower()


# core idea: split each line on spaces, count by host, sort by (-count, host)
# T: O(total chars + D log D), S: O(D) — D distinct domains
def count_domains(lines):
    # count[domain] = num of requests to it
    count = Counter()
    for line in lines:
        # split() with no argument splits on any run of spaces and drops the "\n"
        fields = line.split()
        if len(fields) < 3:
            continue
        count[host_of(fields[2])] += 1

    out = []
    for domain, num in sorted(count.items(), key=lambda kv: (-kv[1], kv[0])):
        out.append(domain + " " + str(num))
    return out


# ==================== follow-up 1 ====================
# input on stdin (HackerRank) -> import sys; count_domains(sys.stdin)

# HackerRank style: lines come on stdin, one output line each; call it instead of main()
def main_stdin():
    for line in count_domains(sys.stdin):
        print(line)


# ==================== follow-up 2 ====================
# only the top k -> count.most_common(k), or a min-heap of size k

# nsmallest keeps a heap of k items: O(D log k) instead of sorting all D domains
def top_k_domains(lines, k):
    # count[domain] = num of requests to it
    count = Counter()
    for line in lines:
        fields = line.split()
        if len(fields) >= 3:
            count[host_of(fields[2])] += 1
    best = heapq.nsmallest(k, count.items(), key=lambda kv: (-kv[1], kv[0]))
    out = []
    for domain, num in best:
        out.append(domain + " " + str(num))
    return out


# ==================== follow-up 3 ====================
# file larger than memory -> iterate the file line by line; only the Counter is kept

# a file object yields one line at a time; only the Counter stays in memory
def count_domains_file(path):
    with open(path) as f:
        return count_domains(f)


# ==================== follow-up 4 ====================
# top 10 urls by requests per second over a rolling window -> deque + Counter

# requests per second of each url over the last `window` seconds
class RollingTopUrls:
    def __init__(self, window):
        self.window = window
        # events = (time, url) of the requests inside the window, oldest first
        self.events = deque()
        # count[url] = num of requests to url inside the window
        self.count = Counter()

    def add(self, t, url):
        self.events.append((t, url))
        self.count[url] += 1

    # top k (url, requests per second) over the window (now - window, now]
    def top(self, now, k):
        while self.events and self.events[0][0] <= now - self.window:
            old_url = self.events.popleft()[1]
            self.count[old_url] -= 1
            if self.count[old_url] == 0:
                del self.count[old_url]
        best = heapq.nsmallest(k, self.count.items(), key=lambda kv: (-kv[1], kv[0]))
        out = []
        for url, num in best:
            out.append((url, num / self.window))
        return out


# ==================== follow-up 5 ====================
# only 5xx responses -> check fields[3][0] == "5" before counting

# keep only the lines whose status (4th field) starts with 5, then count as before
def count_5xx_domains(lines):
    kept = []
    for line in lines:
        fields = line.split()
        if len(fields) >= 4 and fields[3].startswith("5"):
            kept.append(line)
    return count_domains(kept)


# ==================== tests ====================


def test(label, lines, want):
    print(label, "PASS" if count_domains(lines) == want else "FAIL")


def main():
    test("empty", [], [])
    test("one", ["1 GET https://a.com/x 200"], ["a.com 1"])
    test("count-desc", ["1 GET https://a.com/ 200", "2 GET https://b.com/ 200",
                        "3 GET https://b.com/y 404"], ["b.com 2", "a.com 1"])
    test("tie-by-name", ["1 GET https://b.com/ 200", "2 GET https://a.com/ 200"],
         ["a.com 1", "b.com 1"])
    test("port-and-query",
         ["1 GET http://a.com:8080/x 200", "2 GET https://a.com?q=1 200"], ["a.com 2"])
    test("no-scheme-no-path", ["1 GET a.com 200"], ["a.com 1"])
    test("case", ["1 GET https://A.com/ 200", "2 GET https://a.COM/ 200"], ["a.com 2"])
    test("short-line-skipped", ["garbage", "1 GET https://a.com/ 200"], ["a.com 1"])
    test("spaces-and-newline", ["1   GET   https://a.com/   200\n"], ["a.com 1"])


main()

# follow-up:
# 1. input on stdin (HackerRank) -> import sys; count_domains(sys.stdin)
# 2. only the top k -> count.most_common(k), or a min-heap of size k
# 3. file larger than memory -> iterate the file line by line; only the Counter is kept
# 4. top 10 urls by requests per second over a rolling window -> deque + Counter
# 5. only 5xx responses -> check fields[3][0] == "5" before counting
