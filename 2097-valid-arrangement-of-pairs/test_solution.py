import pytest
from solution import Solution


def is_valid(pairs, res):
    if sorted(map(tuple, res)) != sorted(map(tuple, pairs)):
        return False
    return all(res[i - 1][1] == res[i][0] for i in range(1, len(res)))


@pytest.mark.parametrize("pairs", [
    [[5, 1], [4, 5], [11, 9], [9, 4]],
    [[1, 3], [3, 2], [2, 1]],
    [[1, 2], [1, 3], [2, 1]],
    [[0, 1]],
    [[1, 2], [2, 1]],
    [[1, 2], [2, 3], [3, 1], [1, 4], [4, 1]],
    [[10**9, 0], [0, 10**9], [10**9, 5]],
])
def test_valid(pairs):
    assert is_valid(pairs, Solution().validArrangement(pairs))


def test_large_chain():
    pairs = [[i, i + 1] for i in range(100000)]
    assert is_valid(pairs, Solution().validArrangement(pairs))
