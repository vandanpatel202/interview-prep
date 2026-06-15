# 02. Max Area of Island

- **LeetCode:** [#695](https://leetcode.com/problems/max-area-of-island/)
- **Difficulty:** Medium
- **Pattern:** Graphs
- **Target:** Time O(m*n), Space O(m*n)

## Problem

You are given an `m x n` binary matrix `grid`. An island is a group of `1`'s (representing land) connected 4-directionally (horizontal or vertical). You may assume all four edges of the grid are surrounded by water. The area of an island is the number of cells with value `1` in the island. Return the maximum area of an island in `grid`. If there is no island, return `0`.

## Constraints

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 50`
- `grid[i][j]` is either `0` or `1`.

## Examples

### Example 1
```
Input:  grid = [
  [0,0,1,0,0,0,0,1,0,0,0,0,0],
  [0,0,0,0,0,0,0,1,1,1,0,0,0],
  [0,1,1,0,1,0,0,0,0,0,0,0,0],
  [0,1,0,0,1,1,0,0,1,0,1,0,0],
  [0,1,0,0,1,1,0,0,1,1,1,0,0],
  [0,0,0,0,0,0,0,0,0,0,1,0,0],
  [0,0,0,0,0,0,0,1,1,1,0,0,0],
  [0,0,0,0,0,0,0,1,1,0,0,0,0]
]
Output: 6
```

### Example 2
```
Input:  grid = [[0,0,0,0,0,0,0,0]]
Output: 0
```

### Example 3
```
Input:  grid = [[1,1],[1,1]]
Output: 4
```

## Hints

<details><summary>Hint 1 — approach</summary>
Flood-fill from every unvisited land cell. The flood-fill returns the size of the connected component; track the global maximum.
</details>

<details><summary>Hint 2 — counting</summary>
DFS can return `1 + dfs(up) + dfs(down) + dfs(left) + dfs(right)` so each call yields the area of its subtree.
</details>
