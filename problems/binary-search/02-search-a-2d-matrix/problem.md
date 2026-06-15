# 02. Search a 2D Matrix

- **LeetCode:** [#74](https://leetcode.com/problems/search-a-2d-matrix/)
- **Difficulty:** Medium
- **Pattern:** Binary Search
- **Target:** Time O(log(m*n)), Space O(1)

## Problem

You are given an `m x n` integer matrix `matrix` with the following two properties:

- Each row is sorted in non-decreasing order.
- The first integer of each row is greater than the last integer of the previous row.

Given an integer `target`, return `true` if `target` is in `matrix` or `false` otherwise.

## Constraints

- `m == matrix.length`
- `n == matrix[i].length`
- `1 <= m, n <= 100`
- `-10^4 <= matrix[i][j], target <= 10^4`

## Examples

### Example 1
```
Input:  matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 3
Output: true
```

### Example 2
```
Input:  matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 13
Output: false
```

### Example 3
```
Input:  matrix = [[1]], target = 1
Output: true
```

## Hints

<details><summary>Hint 1 — flatten conceptually</summary>
The matrix is effectively one sorted array of length `m * n`. Treat indices `0..m*n-1` and convert each `mid` index to `(row, col)` via divmod.
</details>

<details><summary>Hint 2 — two-step alternative</summary>
You can also binary search the first column to pick the candidate row, then binary search within that row.
</details>
