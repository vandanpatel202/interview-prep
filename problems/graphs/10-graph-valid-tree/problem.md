# 10. Graph Valid Tree

- **LeetCode:** [#261](https://leetcode.com/problems/graph-valid-tree/)
- **Difficulty:** Medium
- **Pattern:** Graphs
- **Target:** Time O(V+E), Space O(V+E)

## Problem

You have a graph of `n` nodes labeled from `0` to `n - 1`. You are given an integer `n` and a list of `edges` where `edges[i] = [a_i, b_i]` indicates that there is an undirected edge between nodes `a_i` and `b_i` in the graph.

Return `True` if the edges of the given graph make up a valid tree, and `False` otherwise.

A valid tree is an undirected graph that is **connected** and has **no cycles**.

## Constraints

- `1 <= n <= 2000`
- `0 <= edges.length <= 5000`
- `edges[i].length == 2`
- `0 <= a_i, b_i < n`
- `a_i != b_i`
- There are no self-loops or repeated edges.

## Examples

### Example 1
```
Input:  n = 5, edges = [[0,1],[0,2],[0,3],[1,4]]
Output: True
```

### Example 2
```
Input:  n = 5, edges = [[0,1],[1,2],[2,3],[1,3],[1,4]]
Output: False   (cycle between 1, 2, 3)
```

### Example 3
```
Input:  n = 4, edges = [[0,1],[2,3]]
Output: False   (disconnected: two components)
```

## Hints

<details><summary>Hint 1 — necessary edge count</summary>
A tree on `n` nodes has exactly `n - 1` edges. Anything more guarantees a cycle; anything less guarantees disconnection. Check the count first.
</details>

<details><summary>Hint 2 — connectivity</summary>
Given `n - 1` edges, the graph is a tree iff it is connected. BFS/DFS from node 0 and confirm you visit all `n` nodes (or union-find with `n - 1` successful unions).
</details>
