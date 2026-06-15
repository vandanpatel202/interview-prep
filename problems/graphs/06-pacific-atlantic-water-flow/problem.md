# 06. Pacific Atlantic Water Flow

- **LeetCode:** [#417](https://leetcode.com/problems/pacific-atlantic-water-flow/)
- **Difficulty:** Medium
- **Pattern:** Graphs
- **Target:** Time O(m*n), Space O(m*n)

## Problem

There is an `m x n` rectangular island that borders both the **Pacific Ocean** and the **Atlantic Ocean**. The Pacific touches the island's left and top edges; the Atlantic touches its right and bottom edges. The island is partitioned into a grid of square cells, where `heights[r][c]` is the height above sea level of cell `(r, c)`.

The island receives rain, and water can flow from any cell to a neighboring 4-directional cell with height **less than or equal to** the current cell's height. Water can also flow into either ocean from any cell adjacent to that ocean's border.

Return a 2D list of grid coordinates `[r, c]` where rain water can flow from cell `(r, c)` to both the Pacific and Atlantic oceans.

## Constraints

- `m == heights.length`
- `n == heights[r].length`
- `1 <= m, n <= 200`
- `0 <= heights[r][c] <= 10^5`

## Examples

### Example 1
```
Input:  heights = [
  [1,2,2,3,5],
  [3,2,3,4,4],
  [2,4,5,3,1],
  [6,7,1,4,5],
  [5,1,1,2,4]
]
Output: [[0,4],[1,3],[1,4],[2,2],[3,0],[3,1],[4,0]]
```

### Example 2
```
Input:  heights = [[1]]
Output: [[0,0]]
```

### Example 3
```
Input:  heights = [[2,1],[1,2]]
Output: [[0,0],[0,1],[1,0],[1,1]]
```

## Hints

<details><summary>Hint 1 — reverse the direction</summary>
Instead of asking "from this cell, can water reach both oceans?", BFS/DFS *outward* from each ocean. A cell is reachable from an ocean if you can walk from the border into the interior moving only to cells with height ≥ current height.
</details>

<details><summary>Hint 2 — intersection</summary>
Compute two visited sets: cells reachable from the Pacific and cells reachable from the Atlantic. The answer is their intersection.
</details>
