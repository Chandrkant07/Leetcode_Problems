from solution import Solution


def brute(nums):
    n = len(nums)
    best, idx = None, 0
    for i in range(n):
        left = sum(nums[: i + 1]) // (i + 1)
        right = sum(nums[i + 1 :]) // (n - i - 1) if i < n - 1 else 0
        d = abs(left - right)
        if best is None or d < best:
            best, idx = d, i
    return idx


def test_example1():
    assert Solution().minimumAverageDifference([2, 5, 3, 9, 5, 3]) == 3


def test_example2():
    assert Solution().minimumAverageDifference([0]) == 0


def test_single_large():
    assert Solution().minimumAverageDifference([100000]) == 0


def test_all_zeros_picks_first():
    assert Solution().minimumAverageDifference([0, 0, 0, 0]) == 0


def test_last_index_wins():
    # last index compares full average against 0
    assert Solution().minimumAverageDifference([4, 2, 0]) == brute([4, 2, 0])


def test_random_against_brute():
    import random

    rng = random.Random(2256)
    for _ in range(300):
        nums = [rng.randint(0, 20) for _ in range(rng.randint(1, 12))]
        assert Solution().minimumAverageDifference(nums) == brute(nums)
