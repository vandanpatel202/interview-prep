# 05. Rotting Oranges

- **LeetCode:** [#994](https://leetcode.com/problems/rotting-oranges/)
- **Difficulty:** Medium
- **Pattern:** Graphs
- **Target:** Time O(m*n), Space O(m*n)

## Problem

You are given an `m x n` grid where each cell can have one of three values:

- `0` representing an empty cell.
- `1` representing a fresh orange.
- `2` representing a rotten orange.

Every minute, any fresh orange that is 4-directionally adjacent to a rotten orange becomes rotten. Return the **minimum number of minutes** that must elapse until no cell has a fresh orange. If this is impossible, return `-1`.

## Constraints

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 10`
- `grid[i][j]` is `0`, `1`, or `2`.

## Examples

### Example 1
```
Input:  grid = [[2,1,1],[1,1,0],[0,1,1]]
Output: 4
```

### Example 2
```
Input:  grid = [[2,1,1],[0,1,1],[1,0,1]]
Output: -1   (bottom-left fresh orange can never be reached)
```

### Example 3
```
Input:  grid = [[0,2]]
Output: 0    (no fresh oranges, already done)
```

## Hints

<details><summary>Hint 1 — approach</summary>
Multi-source BFS from every initially rotten orange. Each BFS level corresponds to one minute. Track fresh-count to know when you're done.
</details>

<details><summary>Hint 2 — termination</summary>
After BFS, if any fresh orange remains, return -1. Otherwise return the number of completed BFS levels (be careful with the empty-fresh case, which returns 0).
</details>
