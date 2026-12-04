# 3884. First Matching Character From Both Ends (Easy)

https://leetcode.com/problems/first-matching-character-from-both-ends/

Given a lowercase string `s` of length `n`, return the smallest index `i` such that `s[i] == s[n - i - 1]`, or -1 if none exists.

## Approach
1. Pairs (i, n-1-i) repeat symmetrically after the middle, so only indices up to the middle need checking.
2. Scan `i` from 0 to `(n+1)//2 - 1` and return the first `i` where the two characters match. For odd `n` the middle index compares with itself, so it always matches.
3. Otherwise return -1.

## Complexity
- Time: O(n).
- Space: O(1).
