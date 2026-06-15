# 01. Number of Islands

- **LeetCode:** [#200](https://leetcode.com/problems/number-of-islands/)
- **Difficulty:** Medium
- **Pattern:** Graphs
- **Target:** Time O(m*n), Space O(m*n)

## Problem

Given an `m x n` 2D binary grid `grid` which represents a map of `'1'`s (land) and `'0'`s (water), return the number of islands. An island is surrounded by water and is formed by connecting adjacent lands horizontally or vertically. You may assume all four edges of the grid are surrounded by water.

## Constraints

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 300`
- `grid[i][j]` is `'0'` or `'1'`.

## Examples

### Example 1
```
Input:  grid = [
  ["1","1","1","1","0"],
  ["1","1","0","1","0"],
  ["1","1","0","0","0"],
  ["0","0","0","0","0"]
]
Output: 1
```

### Example 2
```
Input:  grid = [
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]
]
Output: 3
```

### Example 3
```
Input:  grid = [["0"]]
Output: 0
```

## Hints

<details><summary>Hint 1 — approach</summary>
Scan every cell. When you hit an unvisited '1', start a flood-fill (DFS or BFS) to mark every connected '1' as visited, then increment the island count.
</details>

<details><summary>Hint 2 — bookkeeping</summary>
You can mutate the grid in-place (set visited '1's to '0' or some sentinel) or carry a separate visited set. In-place avoids the extra O(m*n) set.
</details>
