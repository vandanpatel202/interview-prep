# 07. Longest Increasing Path in a Matrix

- **LeetCode:** [#329](https://leetcode.com/problems/longest-increasing-path-in-a-matrix/)
- **Difficulty:** Hard
- **Pattern:** 2-D DP (DFS + memoization)
- **Target:** Time O(m*n), Space O(m*n)

## Problem

Given an `m x n` integers `matrix`, return the length of the longest increasing path in `matrix`.

From each cell, you can either move in four directions: left, right, up, or down. You **may not** move **diagonally** or move **outside the boundary** (i.e., wrap-around is not allowed).

## Constraints

- `m == matrix.length`
- `n == matrix[i].length`
- `1 <= m, n <= 200`
- `0 <= matrix[i][j] <= 2^31 - 1`

## Examples

### Example 1
```
Input:  matrix = [[9,9,4],[6,6,8],[2,1,1]]
Output: 4
Explanation: The longest increasing path is [1, 2, 6, 9].
```

### Example 2
```
Input:  matrix = [[3,4,5],[3,2,6],[2,2,1]]
Output: 4
Explanation: The longest increasing path is [3, 4, 5, 6]. Moving diagonally is not allowed.
```

### Example 3
```
Input:  matrix = [[1]]
Output: 1
```

## Hints

<details><summary>Hint 1 — DFS + memo</summary>
For each cell, recursively explore neighbors with a strictly larger value, returning 1 + max(neighbor results). Cache results per cell.
</details>

<details><summary>Hint 2 — why no visited set</summary>
Because moves must be strictly increasing, cycles are impossible — values along any path are unique. No need for a visited set.
</details>
