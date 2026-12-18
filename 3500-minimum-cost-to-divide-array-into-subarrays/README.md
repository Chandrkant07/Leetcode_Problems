# 3500. Minimum Cost to Divide Array Into Subarrays (Hard)

https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/

Split `nums` into subarrays. The i-th subarray `nums[l..r]` costs `(nums[0] + ... + nums[r] + k * i) * (cost[l] + ... + cost[r])`. Return the minimum total cost.

## Approach
1. Split the cost into two parts: `prefixNums[r] * costSum(l..r)` and `k * i * costSum(l..r)`.
2. The `k * i` part depends on how many subarrays came before, which is awkward. Rewrite it: summing `i * costSum` over all subarrays equals summing, for every subarray start `l`, the cost of everything from `l` to the end. So each new subarray starting at `l` adds `k * suffixCost(l)`, with no need to know `i`.
3. Now `dp[l]` (minimum cost for `nums[l:]`) is `k * suffixCost(l) + min over r of (prefixNums[r] * (prefixCost[r] - prefixCost[l]) + dp[r])`. Fill it from right to left; the answer is `dp[0]`.

## Complexity
- Time: O(n^2).
- Space: O(n).
