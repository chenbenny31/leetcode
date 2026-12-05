// 05 · Requests per Domain From a Log (Cloudflare, reported, Easy) — parse, count, sort
// each log line is "timestamp method url status". Count the requests per domain (the
// host of the url) and return "domain count" lines, most requests first, ties by domain
// (statement reconstructed from a one-line report; ask for the real line format)
//
// clarify:
// domain -> the host: after "://", up to the first '/', ':' or '?'
// case -> hosts compare case-insensitively: lowercase them
// a line with too few fields -> skipped
// order of the output -> count descending, then domain ascending

package main

import (
	"bufio"
	"fmt"
	"os"
	"sort"
	"strings"
)

// host of a url: "https://A.com:8080/x?y" -> "a.com"
func hostOf(url string) string {
	start := strings.Index(url, "://")
	if start != -1 {
		url = url[start+3:]
	}
	end := strings.IndexAny(url, "/:?")
	if end != -1 {
		url = url[:end]
	}
	return strings.ToLower(url)
}

// core idea: split each line on spaces, count by host in a map, sort the keys
// T: O(total chars + D log D), S: O(D) — D distinct domains
func countDomains(lines []string) []string {
	// count[domain] = num of requests to it
	count := map[string]int{}
	for _, line := range lines {
		// Fields splits on any run of spaces and drops empty pieces
		fields := strings.Fields(line)
		if len(fields) < 3 {
			continue
		}
		count[hostOf(fields[2])]++
	}

	// map iteration order is random in Go, so collect the keys and sort them
	domains := []string{}
	for d := range count {
		domains = append(domains, d)
	}
	sort.Slice(domains, func(a, b int) bool {
		if count[domains[a]] != count[domains[b]] {
			return count[domains[a]] > count[domains[b]]
		}
		return domains[a] < domains[b]
	})

	out := []string{}
	for _, d := range domains {
		out = append(out, fmt.Sprintf("%s %d", d, count[d]))
	}
	return out
}

// HackerRank gives the input on stdin: read every line
func readLines() []string {
	lines := []string{}
	scanner := bufio.NewScanner(os.Stdin)
	for scanner.Scan() {
		lines = append(lines, scanner.Text())
	}
	return lines
}

func test(label string, lines []string, want []string) {
	if fmt.Sprint(countDomains(lines)) == fmt.Sprint(want) {
		fmt.Println(label, "PASS")
	} else {
		fmt.Println(label, "FAIL")
	}
}

func main() {
	test("empty", []string{}, []string{})
	test("one", []string{"1 GET https://a.com/x 200"}, []string{"a.com 1"})
	test("count-desc", []string{"1 GET https://a.com/ 200", "2 GET https://b.com/ 200",
		"3 GET https://b.com/y 404"}, []string{"b.com 2", "a.com 1"})
	test("tie-by-name", []string{"1 GET https://b.com/ 200", "2 GET https://a.com/ 200"},
		[]string{"a.com 1", "b.com 1"})
	test("port-and-query", []string{"1 GET http://a.com:8080/x 200",
		"2 GET https://a.com?q=1 200"}, []string{"a.com 2"})
	test("no-scheme-no-path", []string{"1 GET a.com 200"}, []string{"a.com 1"})
	test("case", []string{"1 GET https://A.com/ 200", "2 GET https://a.COM/ 200"},
		[]string{"a.com 2"})
	test("short-line-skipped", []string{"garbage", "1 GET https://a.com/ 200"},
		[]string{"a.com 1"})
	test("extra-spaces", []string{"1   GET   https://a.com/   200"}, []string{"a.com 1"})
}

// follow-up:
// 1. only the top k -> min-heap of size k (container/heap), or sort and cut
// 2. file larger than memory -> scan line by line (as readLines does), keep only the map
// 3. count by registered domain (a.b.com -> b.com) -> keep the last two labels
// 4. top 10 urls by requests per second over a rolling window -> per-url queue of times
// 5. only 5xx responses -> check fields[3][0] == '5' before counting
