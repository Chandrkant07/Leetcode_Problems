import random

from solution import Solution


def brute(grid):
    m, n = len(grid), len(grid[0])

    def ok(r, c, h, d):
        for k in range(h):
            i = r + d * k
            if not 0 <= i < m:
                return False
            for j in range(c - k, c + k + 1):
                if not 0 <= j < n or not grid[i][j]:
                    return False
        return True

    total = 0
    for r in range(m):
        for c in range(n):
            for d in (1, -1):
                h = 2
                while ok(r, c, h, d):
                    total += 1
                    h += 1
    return total


def test_example1():
    assert Solution().countPyramids([[0, 1, 1, 0], [1, 1, 1, 1]]) == 2


def test_example2():
    assert Solution().countPyramids([[1, 1, 1], [1, 1, 1]]) == 2


def test_example3():
    grid = [[1, 1, 1, 1, 0], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [0, 1, 0, 0, 1]]
    assert Solution().countPyramids(grid) == 13


def test_single_cell():
    assert Solution().countPyramids([[1]]) == 0


def test_single_row_and_column():
    assert Solution().countPyramids([[1, 1, 1, 1]]) == 0
    assert Solution().countPyramids([[1], [1], [1]]) == 0


def test_all_barren():
    assert Solution().countPyramids([[0, 0], [0, 0]]) == 0


def test_random_against_brute():
    rng = random.Random(2088)
    for _ in range(300):
        m, n = rng.randint(1, 6), rng.randint(1, 6)
        grid = [[int(rng.random() < 0.75) for _ in range(n)] for _ in range(m)]
        assert Solution().countPyramids(grid) == brute(grid)
