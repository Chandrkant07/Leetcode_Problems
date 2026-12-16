from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        # left[i]: longest non-decreasing run ending at i
        left = [1] * n
        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                left[i] = left[i - 1] + 1

        # right[i]: longest non-decreasing run starting at i
        right = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        best = 1
        for i in range(n):  # replace nums[i]
            before = left[i - 1] if i > 0 else 0
            after = right[i + 1] if i < n - 1 else 0
            best = max(best, before + 1, after + 1)
            if before and after and nums[i - 1] <= nums[i + 1]:
                best = max(best, before + 1 + after)
        return best
