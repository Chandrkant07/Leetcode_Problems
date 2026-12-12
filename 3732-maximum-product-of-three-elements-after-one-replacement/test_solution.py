from itertools import combinations

import pytest

from solution import Solution


def brute(nums):
    best = None
    for i in range(len(nums)):
        for val in (-100000, 0, 100000) + tuple(nums):
            arr = nums[:i] + [val] + nums[i + 1:]
            for c in combinations(arr, 3):
                p = c[0] * c[1] * c[2]
                best = p if best is None else max(best, p)
    return best


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([-5, 7, 0], 3500000),
        ([-4, -2, -1, -3], 1200000),
        ([0, 10, 0], 0),
        ([0, 0, 0], 0),
        ([1, 1, 1], 100000),
        ([100000, -100000, 5], 100000 ** 3),
        ([-1, 2, -3, 4], 1200000),
    ],
)
def test_examples_and_edges(nums, expected):
    assert Solution().maxProduct(nums) == expected


def test_against_brute_force():
    import random

    rng = random.Random(7)
    for _ in range(300):
        n = rng.randint(3, 6)
        nums = [rng.randint(-10, 10) for _ in range(n)]
        assert Solution().maxProduct(nums) == brute(nums)
