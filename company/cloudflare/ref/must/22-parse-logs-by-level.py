# 22 · Group Log Messages by Level (Cloudflare question bank, PracHub, Easy)
# Each log is "timestamp:level:message". timestamp = non-negative int, can exceed
# 2^63 - 1; level = INFO / WARNING / ERROR; message = everything after the second
# colon, kept exactly (spaces too). Return [INFO msgs, WARNING msgs, ERROR msgs],
# each sorted by timestamp numerically (9 before 10); timestamps are unique.
#
# clarify:
# a level word inside the message -> ignored; only the level field decides
# an empty level -> still an empty list in its slot

LEVELS = ["INFO", "WARNING", "ERROR"]


# core idea: split on the first two colons, int() the timestamp, sort each group
# T: O(n log n), S: O(n)
def parse_logs(logs):
    # groups[level] = (timestamp as int, message)
    groups = {}
    for level in LEVELS:
        groups[level] = []
    for line in logs:
        ts, level, message = line.split(":", 2)
        groups[level].append((int(ts), message))

    out = []
    for level in LEVELS:
        entries = sorted(groups[level])
        msgs = []
        for entry in entries:
            msgs.append(entry[1])
        out.append(msgs)
    return out


def test(label, logs, want):
    print(label, "PASS" if parse_logs(logs) == want else "FAIL")


def main():
    logs = ["100:INFO:User logged in", "50:ERROR:Disk full", "75:WARNING:Low memory",
            "200:INFO:User logged out", "25:ERROR:Connection lost"]
    want = [["User logged in", "User logged out"], ["Low memory"],
            ["Connection lost", "Disk full"]]
    test("example", logs, want)
    test("numeric-not-text", ["10:ERROR:Give up", "9:ERROR:Retry"],
         [[], [], ["Retry", "Give up"]])
    big = str(2 ** 70)
    test("huge-ts-and-level-word", [big + ":INFO:ERROR happened", "0:INFO: a  b "],
         [[" a  b ", "ERROR happened"], [], []])


main()

# follow-up:
# 1. huge input, already sorted per source -> k-way merge with a heap per level
# 2. malformed lines -> skip lines without two colons or with an unknown level
