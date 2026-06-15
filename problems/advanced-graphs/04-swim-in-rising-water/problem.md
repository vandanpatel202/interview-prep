# 04. Swim in Rising Water

- **LeetCode:** [#778](https://leetcode.com/problems/swim-in-rising-water/)
- **Difficulty:** Hard
- **Pattern:** Advanced Graphs
- **Target:** Time O(n^2 log n), Space O(n^2)

## Problem

You are given an `n x n` integer matrix `grid` where each value `grid[i][j]` represents the elevation at that point.

It starts raining, and water gradually rises over time. At time `t`, the water level is `t`. You can swim from a square to another 4-directionally adjacent square if and only if the elevation of both squares individually are at most `t`. You can swim infinite distances in zero time. You must stay in the grid during your swim.

Return the **least time** until you can reach the bottom right square `(n-1, n-1)` if you start at the top left square `(0, 0)`.

## Constraints

- `n == grid.length == grid[i].length`
- `1 <= n <= 50`
- `0 <= grid[i][j] < n^2`
- Each value in `grid` is **unique**.

## Examples

### Example 1
```
Input:  grid = [[0,2],[1,3]]
Output: 3
Explanation: At time 3 you can travel (0,0)->(1,0)->(1,1).
```

### Example 2
```
Input:  grid = [[0,1,2,3,4],
                [24,23,22,21,5],
                [12,13,14,15,16],
                [11,17,18,19,20],
                [10,9,8,7,6]]
Output: 16
```

### Example 3
```
Input:  grid = [[0]]
Output: 0
```

## Hints

<details><summary>Hint 1 — graph framing</summary>
Think of it as a shortest-path problem where the "cost" of a path is the maximum cell value along it. Minimize that maximum.
</details>

<details><summary>Hint 2 — Dijkstra variant</summary>
Use a min-heap keyed by the worst (max) elevation seen so far on the path. Pop the smallest, relax neighbors with new_cost = max(curr_cost, grid[ny][nx]). Alternatively, binary search on `t` + BFS, or union-find by adding cells in elevation order.
</details>
