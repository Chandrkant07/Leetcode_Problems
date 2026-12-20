# 2104. Sum of Subarray Ranges (Medium)

https://leetcode.com/problems/sum-of-subarray-ranges/

Given an integer array, return the sum of (largest - smallest) over all of its non-empty subarrays.

## Approach
1. The answer splits into two sums: (sum of the max of every subarray) - (sum of the min of every subarray).
2. For the max sum, count for each `nums[i]` how many subarrays it is the maximum of: with a monotonic stack find the previous greater-or-equal element `left` and the next strictly greater element `right`; that count is `(i - left) * (right - i)`. Ties are broken on one side only so each subarray is counted once.
3. Add `nums[i] * count` for every element. Do the same with a "smaller" comparison for the min sum, and subtract.

## Complexity
- Time: O(n), each index is pushed and popped once per pass.
- Space: O(n) for the stack.
