"""
clarify:
    domain -> host between "://" and first '/', ':' or '?'
    letter-case -> insensitive: lowercase
    malformed line -> skip
    output order -> count descend > domain ascend
"""

from collections import Counter

# host of url: "https://A.com:8080/x?y" -> "a.com"
def host_of(url):
    start = url.find("://")
    if start != -1:
        url = url[start+3:]
    end = len(url)
    for i in range(len(url)):
        if url[i] in "/:?":
            end = i
            break
    return url[:end].lower()

# split each line with spaces, count by host, sort by (-count, host)
def count_domains(lines):
    counts = Counter()
    for line in lines:
        line = line.split()
        if len(line) < 3:
            continue
        counts[host_of(line[2])] += 1

    out = []
    for domain, num in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])):
        out.append(domain + " " + str(num))
    return out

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
