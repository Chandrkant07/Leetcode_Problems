# 2097. Valid Arrangement of Pairs (Hard)

https://leetcode.com/problems/valid-arrangement-of-pairs/

Given pairs `[start, end]`, return any ordering where each pair's end equals the next pair's start.

## Approach
1. Treat each pair as a directed edge `start -> end`; a valid arrangement is an Eulerian path.
2. The path starts at the node with out-degree minus in-degree equal to 1; if none exists (Eulerian circuit), any start node works.
3. Run an iterative Hierholzer's algorithm: follow unused edges with a stack, pop a node to the path when it has no edges left, then reverse the path.
4. Convert consecutive nodes of the path back into pairs.

## Complexity
- Time: O(n).
- Space: O(n).
