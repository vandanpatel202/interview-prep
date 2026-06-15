# 07. Surrounded Regions

- **LeetCode:** [#130](https://leetcode.com/problems/surrounded-regions/)
- **Difficulty:** Medium
- **Pattern:** Graphs
- **Target:** Time O(m*n), Space O(m*n)

## Problem

Given an `m x n` matrix `board` containing `'X'` and `'O'`, capture all regions that are 4-directionally surrounded by `'X'`. A region is captured by flipping all `'O'`s into `'X'`s in that surrounded region. Modify `board` **in place**.

A region is "surrounded" if it has no `'O'` on the border and cannot be connected through `'O'`s to a border `'O'`.

## Constraints

- `m == board.length`
- `n == board[i].length`
- `1 <= m, n <= 200`
- `board[i][j]` is `'X'` or `'O'`.

## Examples

### Example 1
```
Input:  board = [
  ["X","X","X","X"],
  ["X","O","O","X"],
  ["X","X","O","X"],
  ["X","O","X","X"]
]
Output: [
  ["X","X","X","X"],
  ["X","X","X","X"],
  ["X","X","X","X"],
  ["X","O","X","X"]
]
```

### Example 2
```
Input:  board = [["X"]]
Output: [["X"]]
```

### Example 3
```
Input:  board = [["O","O"],["O","O"]]
Output: [["O","O"],["O","O"]]   (all border-touching, none captured)
```

## Hints

<details><summary>Hint 1 — invert the question</summary>
Don't look for surrounded regions directly. Instead, find `'O'`s that **cannot** be captured: they are exactly the ones connected to a border `'O'`.
</details>

<details><summary>Hint 2 — mark and sweep</summary>
DFS/BFS from every border `'O'`, marking reachable cells with a sentinel like `'#'`. Then do a final pass: convert remaining `'O'` → `'X'`, and `'#'` → `'O'`.
</details>
