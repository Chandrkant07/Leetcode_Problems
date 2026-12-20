import random

from solution import Solution


def brute(nums):
    total = 0
    for i in range(len(nums)):
        lo = hi = nums[i]
        for j in range(i, len(nums)):
            lo = min(lo, nums[j])
            hi = max(hi, nums[j])
            total += hi - lo
    return total


def test_example1():
    assert Solution().subArrayRanges([1, 2, 3]) == 4


def test_example2():
    assert Solution().subArrayRanges([1, 3, 3]) == 4


def test_example3():
    assert Solution().subArrayRanges([4, -2, -3, 4, 1]) == 59


def test_single():
    assert Solution().subArrayRanges([7]) == 0


def test_all_equal():
    assert Solution().subArrayRanges([5, 5, 5, 5]) == 0


def test_extremes():
    assert Solution().subArrayRanges([-10**9, 10**9]) == 2 * 10**9


def test_random_against_brute():
    rng = random.Random(2104)
    for _ in range(300):
        nums = [rng.randint(-5, 5) for _ in range(rng.randint(1, 12))]
        assert Solution().subArrayRanges(nums) == brute(nums)
