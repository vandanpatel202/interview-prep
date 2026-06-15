# 02. Spiral Matrix

- **LeetCode:** [#54](https://leetcode.com/problems/spiral-matrix/)
- **Difficulty:** Medium
- **Pattern:** Math & Geometry
- **Target:** Time O(m*n), Space O(1) extra

## Problem

Given an `m x n` matrix, return *all elements of the matrix in spiral order* (clockwise, starting at the top-left).

## Constraints

- `m == matrix.length`
- `n == matrix[i].length`
- `1 <= m, n <= 10`
- `-100 <= matrix[i][j] <= 100`

## Examples

### Example 1
```
Input:  matrix = [[1,2,3],[4,5,6],[7,8,9]]
Output: [1,2,3,6,9,8,7,4,5]
```

### Example 2
```
Input:  matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]
Output: [1,2,3,4,8,12,11,10,9,5,6,7]
```

### Example 3
```
Input:  matrix = [[1,2,3]]
Output: [1,2,3]
```

## Hints

<details><summary>Hint 1 — boundaries</summary>
Track four moving boundaries: top, bottom, left, right. Walk one direction, then shrink that boundary inward.
</details>

<details><summary>Hint 2 — termination</summary>
Stop when top > bottom or left > right. Check after each side to avoid double-counting the final row/column.
</details>
