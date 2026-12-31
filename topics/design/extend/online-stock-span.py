# problem:
# LC 901 Online Stock Span
# Report consecutive days ending today priced at most today's value

# clarify:
# equal prices -> included

# design:
# stack of (price, span), pop while <= price


# LC 901: span = num of consecutive days up to today with a price <= today's
# T: O(1) amortized per call, S: O(n)
class StockSpanner:
    def __init__(self):
        # (price, span); prices strictly decrease toward the top
        self.stack = []

    def next(self, price):
        span = 1
        # a day with a smaller or equal price is inside today's span from now on
        while self.stack and self.stack[-1][0] <= price:
            span += self.stack.pop()[1]
        self.stack.append((price, span))
        return span


def test(label, got, want):
    print(label, "PASS" if got == want else "FAIL")


def main():
    s = StockSpanner()
    test("decreasing", s.next(4) == 1 and s.next(2) == 1, True)
    test("equal", s.next(4), 3)


main()


# follow-up:
# 1. strict span -> stop popping at equal prices
# 2. related problem -> stack/must/daily-temperatures.py
