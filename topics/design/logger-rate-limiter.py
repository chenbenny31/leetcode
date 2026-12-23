# problem:
# LC 359 Logger Rate Limiter (Easy)
# shouldPrintMessage(timestamp, message) is true only if the message was not printed
# in the last 10 seconds

# clarify:
# timestamps -> non-decreasing (LC), several messages may share one
# exactly 10 s after the last print -> prints again
# rejected call -> does not push the next time back
# memory -> entries are never evicted

# design:
# hash map of next allowed time
# map message -> first time it may print again


# T: O(len) average per call, S: O(total len of distinct messages)
class Logger:
    def __init__(self):
        self.next_allowed = {}

    def shouldPrintMessage(self, timestamp, message):
        if timestamp < self.next_allowed.get(message, 0):
            return False
        self.next_allowed[message] = timestamp + 10
        return True


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    log = Logger()
    test("first", log.shouldPrintMessage(1, 'hi'), True)
    test("blocked", log.shouldPrintMessage(10, 'hi'), False)
    test("allowed", log.shouldPrintMessage(11, 'hi'), True)


main()


# follow-up:
# 1. bound memory -> expire messages using a time-ordered queue
# 2. concurrent calls -> lock the lookup and update together
