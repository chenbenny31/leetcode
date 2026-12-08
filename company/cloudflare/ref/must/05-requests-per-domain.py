# 05 · Requests per Domain From a Log (PracHub's list, Easy) — parse, count, sort
# each log line is "timestamp method url status". Count the requests per domain (the
# host of the url) and return "domain count" lines, most requests first, ties by domain
# (statement reconstructed from a one-line report; ask for the real line format)
#
# clarify:
# domain -> the host: after "://", up to the first '/', ':' or '?'
# case -> hosts compare case-insensitively: lowercase them
# a line with too few fields -> skipped
# order of the output -> count descending, then domain ascending

from collections import Counter, deque


# host of a url: "https://A.com:8080/x?y" -> "a.com"
def host_of(url):
    start = url.find("://")
    if start != -1:
        url = url[start + 3:]
    end = len(url)
    for pos in range(len(url)):
        if url[pos] in "/:?":
            end = pos
            break
    return url[:end].lower()


# core idea: split each line on spaces, count by host, sort by (-count, host)
# T: O(total chars + D log D), S: O(D) — D distinct domains
def count_domains(lines):
    # counts[domain] = num of requests to it
    counts = Counter()
    for line in lines:
        # split() with no argument splits on any run of spaces and drops the "\n"
        fields = line.split()
        if len(fields) < 3:
            continue
        counts[host_of(fields[2])] += 1

    out = []
    for domain, cnt in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])):
        out.append(domain + " " + str(cnt))
    return out


# ==================== follow-up 1 ====================
# top 10 urls by requests per second over a rolling window -> deque + Counter

# record(t, url) comes in time order; top(now, k) = the k urls with the most requests
# in (now - window, now]; requests per second = count / window, so the order is the same
# T: amortized O(1) record, O(U log U) top with U urls in the window, S: O(window load)
class RollingTop:
    def __init__(self, window):
        self.window = window
        # recent = (time, url) of the requests still in the window, oldest first
        self.recent = deque()
        # counts[url] = num of requests to url inside the window
        self.counts = Counter()

    def record(self, t, url):
        self.recent.append((t, url))
        self.counts[url] += 1

    def top(self, now, k):
        while self.recent and self.recent[0][0] <= now - self.window:
            old_url = self.recent.popleft()[1]
            self.counts[old_url] -= 1
            if self.counts[old_url] == 0:
                del self.counts[old_url]
        ranked = sorted(self.counts.items(), key=lambda kv: (-kv[1], kv[0]))
        return ranked[:k]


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
