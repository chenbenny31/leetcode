# problem:
# LC 1242 Web Crawler Multithreaded (Medium, premium)
# crawl every url with startUrl's hostname via htmlParser.getUrls, fetching
# concurrently; return all reached urls

# clarify:
# url form -> "http://host[/path]", assumed (given)
# links to other hosts -> skipped, never fetched
# cycles or repeated links -> each url is fetched once (seen set)
# output order -> any

# design:
# threaded BFS
# workers fetch links, the coordinator alone checks and updates seen


from concurrent.futures import ThreadPoolExecutor


# T: O(V + E) work for bounded URL lengths, S: O(V + E)
def crawl(start_url, html_parser):
    host = start_url.split("/")[2]
    seen = {start_url}
    level = [start_url]
    with ThreadPoolExecutor(max_workers=8) as pool:
        while level:
            links = pool.map(html_parser.getUrls, level)
            level = []
            for page in links:
                for nxt in page:
                    if nxt.split("/")[2] == host and nxt not in seen:
                        seen.add(nxt)
                        level.append(nxt)
    return list(seen)


def test(label, links, want):
    class Parser:
        def getUrls(self, url):
            return links

    got = sorted(crawl("http://a", Parser()))
    print(label, "PASS" if got == want else "FAIL")


def main():
    links = ["http://a", "http://a/x", "http://b"]
    test("same-host", links, ["http://a", "http://a/x"])
    test("isolated", [], ["http://a"])


main()


# follow-up:
# 1. slow pages -> schedule completed futures first
# 2. retry errors -> track attempt budgets separately from seen
