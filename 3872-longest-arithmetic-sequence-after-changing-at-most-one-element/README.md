# 3872. Longest Arithmetic Sequence After Changing At Most One Element (Medium)

https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/

Replace at most one element with any integer, then return the length of the longest subarray whose consecutive differences are all equal.

## Approach
1. Compute `left[i]`, the longest arithmetic run ending at `i`, and `right[i]`, the longest one starting at `i`.
2. Any run that does not cover the whole array can grow by one by replacing the element next to it: `left[i] + 1` or `right[i] + 1`.
3. Replacing a middle element `nums[i]` can join both sides. This needs `nums[i+1] - nums[i-1]` to be even, with common difference `d` equal to half of it. The run on each side is added in full only if its difference is also `d`; otherwise only the direct neighbour counts.
4. The answer is the maximum over all these cases.

## Complexity
- Time: O(n).
- Space: O(n).
