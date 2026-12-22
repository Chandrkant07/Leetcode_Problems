# 3545. Minimum Deletions for At Most K Distinct Characters (Easy)

https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/

Given a string `s` and an integer `k`, delete as few characters as possible so the string has at most `k` distinct characters.

## Approach
1. Count how often each character appears.
2. If there are already at most `k` distinct characters, nothing needs deleting.
3. Otherwise, some characters must disappear completely. To delete the fewest letters, remove the characters that appear least often: sort the counts and add up the smallest `distinct - k` of them.

## Complexity
- Time: O(n + m log m), n = length of `s`, m = distinct characters (at most 26).
- Space: O(m).
