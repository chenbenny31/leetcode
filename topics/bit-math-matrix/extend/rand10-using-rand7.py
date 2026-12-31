# problem:
# LC 470 Implement Rand10() Using Rand7() (Medium)
# build a uniform 1..10 generator from a uniform 1..7 generator only

# clarify:
# source of randomness -> rand7() only, here a stand-in on rand()
# worst case -> no bound on the retries, O(1) expected

# design:
# rejection sampling
# (rand7() - 1) * 7 + rand7() is 1..49, retry past 40


import random


def rand7():
    return random.randint(1, 7)


# T: O(1) expected (accept prob 40/49), S: O(1)
def rand10():
    while True:
        val = (rand7() - 1) * 7 + rand7()
        if val <= 40:
            return (val - 1) % 10 + 1


def test():
    for _ in range(100):
        if not 1 <= rand10() <= 10:
            print("range", "FAIL")
            return
    print("range", "PASS")


def main():
    test()


main()


# follow-up:
# 1. reuse rejected outcomes -> expand leftover states with another rand7
# 2. related problem -> design/must/shuffle-an-array.py
