# 02. Min Cost to Connect All Points

- **LeetCode:** [#1584](https://leetcode.com/problems/min-cost-to-connect-all-points/)
- **Difficulty:** Medium
- **Pattern:** Advanced Graphs
- **Target:** Time O(n^2 log n), Space O(n^2)

## Problem

You are given an array `points` representing integer coordinates of some points on a 2D plane, where `points[i] = [x_i, y_i]`.

The cost of connecting two points `[x_i, y_i]` and `[x_j, y_j]` is the **Manhattan distance** between them: `|x_i - x_j| + |y_i - y_j|`.

Return the minimum cost to make all points connected. All points are connected if there is exactly one simple path between any two points.

## Constraints

- `1 <= points.length <= 1000`
- `-10^6 <= x_i, y_i <= 10^6`
- All pairs `(x_i, y_i)` are distinct.

## Examples

### Example 1
```
Input:  points = [[0,0],[2,2],[3,10],[5,2],[7,0]]
Output: 20
```

### Example 2
```
Input:  points = [[3,12],[-2,5],[-4,1]]
Output: 18
```

### Example 3
```
Input:  points = [[0,0]]
Output: 0
```

## Hints

<details><summary>Hint 1 — MST problem</summary>
This is a classic Minimum Spanning Tree problem on a complete graph where edges are Manhattan distances.
</details>

<details><summary>Hint 2 — algorithm choice</summary>
Prim's algorithm with a heap runs in O(n^2 log n) and is straightforward to implement on a dense graph. Kruskal's with union-find also works if you generate and sort all C(n, 2) edges.
</details>
