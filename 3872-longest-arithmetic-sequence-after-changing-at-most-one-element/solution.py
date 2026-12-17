from typing import List


class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # left[i]: longest arithmetic subarray ending at i
        # right[i]: longest arithmetic subarray starting at i
        left = [1] + [2] * (n - 1)
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1

        right = [2] * (n - 1) + [1]
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1

        # Replace an end neighbour: extend a run by one element.
        best = max(max(left[:-1]), max(right[1:])) + 1

        # Replace nums[i] so that it joins the runs on both sides.
        for i in range(1, n - 1):
            gap = nums[i + 1] - nums[i - 1]
            if gap % 2:
                continue
            d = gap // 2
            length = 3
            if i >= 2 and nums[i - 1] - nums[i - 2] == d:
                length += left[i - 1] - 1
            if i + 2 < n and nums[i + 2] - nums[i + 1] == d:
                length += right[i + 1] - 1
            best = max(best, length)

        return best
