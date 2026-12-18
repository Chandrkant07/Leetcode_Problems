from itertools import product

from solution import Solution


def brute(nums, cost, k):
    n = len(nums)
    best = None
    for cuts in product([0, 1], repeat=n - 1):
        total, l, idx, prefix = 0, 0, 1, 0
        for r in range(n):
            prefix += nums[r]
            if r == n - 1 or cuts[r]:
                total += (prefix + k * idx) * sum(cost[l:r + 1])
                l, idx = r + 1, idx + 1
        best = total if best is None else min(best, total)
    return best


def test_example1():
    assert Solution().minimumCost([3, 1, 4], [4, 6, 6], 1) == 110


def test_example2():
    assert Solution().minimumCost(
        [4, 8, 5, 1, 14, 2, 2, 12, 1], [7, 2, 8, 4, 2, 2, 1, 1, 2], 7
    ) == 985


def test_single_element():
    assert Solution().minimumCost([5], [3], 2) == (5 + 2) * 3


def test_against_brute_force():
    import random
    rng = random.Random(0)
    for _ in range(300):
        n = rng.randint(1, 8)
        nums = [rng.randint(1, 20) for _ in range(n)]
        cost = [rng.randint(1, 20) for _ in range(n)]
        k = rng.randint(1, 20)
        assert Solution().minimumCost(nums, cost, k) == brute(nums, cost, k)
