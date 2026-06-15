# 01. Unique Paths

- **LeetCode:** [#62](https://leetcode.com/problems/unique-paths/)
- **Difficulty:** Medium
- **Pattern:** 2-D DP
- **Target:** Time O(m*n), Space O(m*n) (or O(n) with rolling array)

## Problem

There is a robot on an `m x n` grid. The robot starts at the top-left corner (`grid[0][0]`). The robot tries to move to the bottom-right corner (`grid[m-1][n-1]`). The robot can only move either down or right at any point in time.

Given the two integers `m` and `n`, return the number of possible unique paths the robot can take to reach the bottom-right corner.

## Constraints

- `1 <= m, n <= 100`
- The answer fits in a 32-bit signed integer.

## Examples

### Example 1
```
Input:  m = 3, n = 7
Output: 28
```

### Example 2
```
Input:  m = 3, n = 2
Output: 3
Explanation: From the top-left, there are 3 ways to reach the bottom-right:
1. Right -> Down -> Down
2. Down -> Down -> Right
3. Down -> Right -> Down
```

### Example 3
```
Input:  m = 1, n = 1
Output: 1
```

## Hints

<details><summary>Hint 1 — recurrence</summary>
Let dp[i][j] = number of unique paths to cell (i, j). Then dp[i][j] = dp[i-1][j] + dp[i][j-1], with the first row and column being all 1s.
</details>

<details><summary>Hint 2 — space</summary>
You only need the previous row to compute the next, so a 1-D array of length n suffices.
</details>
