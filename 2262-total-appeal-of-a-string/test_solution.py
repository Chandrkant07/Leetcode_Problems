import random

from solution import Solution


def brute(s):
    n = len(s)
    return sum(len(set(s[i:j])) for i in range(n) for j in range(i + 1, n + 1))


def test_example1():
    assert Solution().appealSum("abbca") == 28


def test_example2():
    assert Solution().appealSum("code") == 20


def test_single():
    assert Solution().appealSum("a") == 1


def test_all_same():
    # every substring has appeal 1, so the answer is the substring count
    assert Solution().appealSum("aaaa") == 10


def test_random_against_brute_force():
    rng = random.Random(2262)
    for _ in range(300):
        s = "".join(rng.choice("abcd") for _ in range(rng.randint(1, 15)))
        assert Solution().appealSum(s) == brute(s)


def test_max_length():
    n = 10**5
    assert Solution().appealSum("z" * n) == n * (n + 1) // 2
