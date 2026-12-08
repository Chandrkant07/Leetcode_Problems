# 2256. Minimum Average Difference (Medium)

https://leetcode.com/problems/minimum-average-difference/

For each index `i`, compare the (rounded-down) average of the first `i + 1` numbers with the (rounded-down) average of the rest (0 if there are none). Return the index where the absolute difference is smallest; on ties, the smallest index.

## Approach
1. Compute the total sum once.
2. Walk left to right keeping a running prefix sum. At index `i`, the left average is `prefix // (i + 1)` and the right average is `(total - prefix) // (n - i - 1)`, or 0 at the last index.
3. Track the smallest absolute difference, updating only on a strictly smaller value so the earliest index wins ties.

## Complexity
- Time: O(n).
- Space: O(1).
