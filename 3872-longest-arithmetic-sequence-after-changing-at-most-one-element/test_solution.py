import random

from solution import Solution


def brute(nums):
    def longest(a):
        best = 0
        for i in range(len(a)):
            j = i + 1
            while j < len(a) and a[j] - a[j - 1] == a[i + 1] - a[i]:
                j += 1
            best = max(best, j - i)
        return best

    best = longest(nums)
    for i in range(len(nums)):
        for v in range(-12, 20):
            best = max(best, longest(nums[:i] + [v] + nums[i + 1:]))
    return best


def test_example1():
    assert Solution().longestArithmetic([9, 7, 5, 10, 1]) == 5


def test_example2():
    assert Solution().longestArithmetic([1, 2, 6, 7]) == 3


def test_already_arithmetic():
    assert Solution().longestArithmetic([2, 4, 6, 8]) == 4
    assert Solution().longestArithmetic([5, 5, 5, 5, 5]) == 5


def test_replace_first_or_last():
    assert Solution().longestArithmetic([9, 2, 3, 4]) == 4
    assert Solution().longestArithmetic([1, 2, 3, 9]) == 4


def test_odd_gap_cannot_be_bridged():
    assert Solution().longestArithmetic([1, 2, 3, 9, 6, 7, 8]) == 4


def test_large():
    nums = list(range(1, 100001))
    nums[50000] = 1
    assert Solution().longestArithmetic(nums) == 100000


def test_random_against_brute_force():
    rng = random.Random(3872)
    for _ in range(500):
        nums = [rng.randint(1, 6) for _ in range(rng.randint(4, 8))]
        assert Solution().longestArithmetic(nums) == brute(nums), nums
