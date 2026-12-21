# 2060. Check if an Original String Exists Given Two Encoded Strings (Hard)

https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/

Two strings are encoded by replacing some pieces of an original string with their lengths. Decide whether one original string could produce both encodings.

## Approach
1. Walk both strings with pointers `i` (in `s1`) and `j` (in `s2`) and track `diff` = characters covered by `s1` minus characters covered by `s2`.
2. If `s1[i]` starts a digit run, try every prefix of that run (`1`, `12`, `123`) as a number and add it to `diff`. Same for `s2[j]`, subtracting.
3. With letters on both sides: if `diff > 0`, `s1` is ahead, so a letter of `s2` fills a wildcard (`diff - 1`); if `diff < 0`, the reverse. If `diff == 0`, both letters must match.
4. Success when both strings are used up and `diff == 0`. Memoize on `(i, j, diff)`.

## Complexity
- Time: O(n1 * n2 * D), where D (about 2000) is the range of `diff`; each state does O(1) work since digit runs are at most 3 long.
- Space: O(n1 * n2 * D) for the memo.
