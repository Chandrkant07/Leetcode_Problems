import pytest

from solution import Solution


def simulate(n):
    bulbs = [False] * (n + 1)
    for step in range(1, n + 1):
        for i in range(step, n + 1, step):
            bulbs[i] = not bulbs[i]
    return sum(bulbs)


@pytest.mark.parametrize("n, expected", [(3, 1), (0, 0), (1, 1)])
def test_examples(n, expected):
    assert Solution().bulbSwitch(n) == expected


@pytest.mark.parametrize("n, expected", [(15, 3), (16, 4), (17, 4)])
def test_around_perfect_square(n, expected):
    assert Solution().bulbSwitch(n) == expected


def test_max_n():
    assert Solution().bulbSwitch(10**9) == 31622


def test_matches_simulation():
    for n in range(200):
        assert Solution().bulbSwitch(n) == simulate(n)
