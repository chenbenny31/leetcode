# 05 · Parse a URL (ByteDance AI Infra round 1, xhs [8][9][10]; ACM mode, no urllib)
# parse_url("https://example.com:8443/a/b?x=1&y=2#top") returns a dict with scheme,
# host, port, path, query (key -> value) and fragment. Missing parts get defaults:
# port by scheme (http 80, https 443, else -1), path "/", query {}, fragment "".
#
# clarify:
# no "://" -> invalid, return None
# order -> fragment is everything after the first "#", so it may contain "?"
# query key without "=" -> value ""; repeated key -> last one wins (follow-up 2)
# user info ("user@host"), IPv6 hosts, percent-encoding -> out of scope (follow-ups)
# core idea: peel parts off from the outside in: scheme, fragment, query, path, port.

import sys

DEFAULT_PORT = {"http": 80, "https": 443}


# T: O(len(url)), S: O(len(url))
def parse_url(url):
    scheme, sep, rest = url.partition("://")
    if not sep or not scheme:
        return None
    rest, _, fragment = rest.partition("#")
    rest, _, query_text = rest.partition("?")

    slash = rest.find("/")
    if slash == -1:
        authority = rest
        path = "/"
    else:
        authority = rest[:slash]
        path = rest[slash:]

    host, colon, port_text = authority.partition(":")
    if colon:
        port = int(port_text)
    else:
        port = DEFAULT_PORT.get(scheme, -1)

    # query[key] = value from "key=value"
    query = {}
    for pair in query_text.split("&"):
        if not pair:
            continue
        key, _, value = pair.partition("=")
        query[key] = value

    return {"scheme": scheme, "host": host, "port": port, "path": path,
            "query": query, "fragment": fragment}


# ACM mode: one URL per line on stdin, one result per line on stdout.
def acm_main():
    for line in sys.stdin:
        url = line.strip()
        if not url:
            continue
        parts = parse_url(url)
        if parts is None:
            print("invalid")
        else:
            print(parts["scheme"], parts["host"], parts["port"], parts["path"])


def test(label, url, want):
    print(label, "PASS" if parse_url(url) == want else "FAIL")


def main():
    test("full", "https://example.com:8443/a/b?x=1&y=2#top",
         {"scheme": "https", "host": "example.com", "port": 8443, "path": "/a/b",
          "query": {"x": "1", "y": "2"}, "fragment": "top"})
    test("defaults", "http://example.com",
         {"scheme": "http", "host": "example.com", "port": 80, "path": "/",
          "query": {}, "fragment": ""})
    test("question-in-fragment", "http://h/p#a?b",
         {"scheme": "http", "host": "h", "port": 80, "path": "/p",
          "query": {}, "fragment": "a?b"})
    test("empty-values", "ftp://h/?k=&flag",
         {"scheme": "ftp", "host": "h", "port": -1, "path": "/",
          "query": {"k": "", "flag": ""}, "fragment": ""})
    test("no-scheme", "example.com/a", None)


main()

# follow-up:
# 1. user info -> split authority at the last "@" before splitting host and port
# 2. repeated keys -> query[key] = list of values, append in order
# 3. percent-encoding -> decode "%XX" by hand: int(text[pos + 1:pos + 3], 16)
# 4. IPv6 "[::1]:8080" -> host is up to "]", port after the "]:" (":" can't split it)
# 5. bad port "h:abc" -> validate digits and 0..65535 instead of int() raising
