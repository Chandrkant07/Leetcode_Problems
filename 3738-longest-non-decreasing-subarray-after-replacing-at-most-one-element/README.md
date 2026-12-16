# 3738. Longest Non-Decreasing Subarray After Replacing at Most One Element (Medium)

https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/

Replace at most one element with any integer and return the length of the longest non-decreasing subarray you can get.

## Approach
1. `left[i]` is the length of the longest non-decreasing run ending at `i`; `right[i]` is the length of the longest one starting at `i`.
2. Try replacing each `nums[i]`. It can always extend the run before it (`left[i-1] + 1`) or the run after it (`right[i+1] + 1`).
3. If `nums[i-1] <= nums[i+1]`, a value between them joins both runs: `left[i-1] + 1 + right[i+1]`.
4. The answer is the best over all `i`. An already sorted array is covered too, since replacing an element with itself is allowed.

## Complexity
- Time: O(n).
- Space: O(n).
