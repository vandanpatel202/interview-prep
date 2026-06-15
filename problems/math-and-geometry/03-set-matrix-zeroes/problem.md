# 03. Set Matrix Zeroes

- **LeetCode:** [#73](https://leetcode.com/problems/set-matrix-zeroes/)
- **Difficulty:** Medium
- **Pattern:** Math & Geometry
- **Target:** Time O(m*n), Space O(1)

## Problem

Given an `m x n` integer matrix, if an element is `0`, set its entire row and column to `0`s. You must do it **in-place**.

## Constraints

- `m == matrix.length`
- `n == matrix[0].length`
- `1 <= m, n <= 200`
- `-2^31 <= matrix[i][j] <= 2^31 - 1`

## Examples

### Example 1
```
Input:  matrix = [[1,1,1],[1,0,1],[1,1,1]]
Output: [[1,0,1],[0,0,0],[1,0,1]]
```

### Example 2
```
Input:  matrix = [[0,1,2,0],[3,4,5,2],[1,3,1,5]]
Output: [[0,0,0,0],[0,4,5,0],[0,3,1,0]]
```

### Example 3
```
Input:  matrix = [[1]]
Output: [[1]]
```

## Hints

<details><summary>Hint 1 — markers</summary>
Use the first row and first column of the matrix itself as marker flags for which rows / columns to zero.
</details>

<details><summary>Hint 2 — first row/col</summary>
Track separately whether the first row and first column themselves originally contained a zero, then handle them last.
</details>
