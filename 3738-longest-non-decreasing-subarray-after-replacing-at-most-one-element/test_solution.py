import random

from solution import Solution


def brute(nums):
    """Try every subarray and every replaced index."""
    def ok(a):
        return all(x <= y for x, y in zip(a, a[1:]))

    best = 1
    for i in range(len(nums)):
        for j in range(i + 1, len(nums) + 1):
            sub = nums[i:j]
            # Dropping one element leaves a sorted list exactly when that
            # element can be replaced to make the subarray non-decreasing.
            if ok(sub) or any(ok(sub[:k] + sub[k + 1:]) for k in range(len(sub))):
                best = max(best, len(sub))
    return best


def test_example1():
    assert Solution().longestSubarray([1, 2, 3, 1, 2]) == 4


def test_example2():
    assert Solution().longestSubarray([2, 2, 2, 2, 2]) == 5


def test_single():
    assert Solution().longestSubarray([7]) == 1


def test_two_decreasing():
    assert Solution().longestSubarray([5, 1]) == 2


def test_strictly_decreasing():
    assert Solution().longestSubarray([5, 4, 3, 2, 1]) == 2


def test_bridge_two_runs():
    assert Solution().longestSubarray([1, 2, 100, 3, 4]) == 5


def test_equal_neighbours_can_be_bridged():
    assert Solution().longestSubarray([3, 9, 3]) == 3


def test_negative_values():
    assert Solution().longestSubarray([-10**9, 10**9, -5, 0]) == 4


def test_random_against_brute_force():
    rng = random.Random(3738)
    for _ in range(1000):
        nums = [rng.randint(-4, 4) for _ in range(rng.randint(1, 9))]
        assert Solution().longestSubarray(nums) == brute(nums), nums


def test_large_input():
    assert Solution().longestSubarray(list(range(10**5))) == 10**5
