# 11. Number of Connected Components in an Undirected Graph

- **LeetCode:** [#323](https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/)
- **Difficulty:** Medium
- **Pattern:** Graphs
- **Target:** Time O(V+E), Space O(V+E)

## Problem

You have a graph of `n` nodes. You are given an integer `n` and an array `edges` where `edges[i] = [a_i, b_i]` indicates that there is an undirected edge between `a_i` and `b_i` in the graph. Return the **number of connected components** in the graph.

## Constraints

- `1 <= n <= 2000`
- `0 <= edges.length <= 5000`
- `edges[i].length == 2`
- `0 <= a_i, b_i < n`
- `a_i != b_i`
- There are no repeated edges.

## Examples

### Example 1
```
Input:  n = 5, edges = [[0,1],[1,2],[3,4]]
Output: 2
```

### Example 2
```
Input:  n = 5, edges = [[0,1],[1,2],[2,3],[3,4]]
Output: 1
```

### Example 3
```
Input:  n = 4, edges = []
Output: 4
```

## Hints

<details><summary>Hint 1 — union-find</summary>
Start with each node its own component (`n` components). Each successful union (joining two distinct roots) decrements the component count by one.
</details>

<details><summary>Hint 2 — BFS/DFS alternative</summary>
Build an adjacency list and DFS from every unvisited node; each fresh DFS launch is a new component.
</details>
