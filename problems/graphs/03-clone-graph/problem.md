# 03. Clone Graph

- **LeetCode:** [#133](https://leetcode.com/problems/clone-graph/)
- **Difficulty:** Medium
- **Pattern:** Graphs
- **Target:** Time O(V+E), Space O(V)

## Problem

Given a reference of a node in a **connected** undirected graph, return a **deep copy** (clone) of the graph. Each node in the graph contains a value (`int`) and a list (`List[Node]`) of its neighbors.

```
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
```

The graph is represented in test cases using an adjacency list. For each node, its `val` equals the index in the adjacency list (1-indexed). The given node is always the first node with `val = 1`. If the given node is `None`, return `None`.

## Constraints

- The number of nodes in the graph is in the range `[0, 100]`.
- `1 <= Node.val <= 100`
- `Node.val` is unique for each node.
- There are no repeated edges and no self-loops.
- The graph is connected and all nodes can be visited starting from the given node.

## Examples

### Example 1
```
Input:  adjList = [[2,4],[1,3],[2,4],[1,3]]
Output: [[2,4],[1,3],[2,4],[1,3]]
```

### Example 2
```
Input:  adjList = [[]]
Output: [[]]
(graph has one node with no neighbors)
```

### Example 3
```
Input:  adjList = []
Output: []
(empty graph; node is None)
```

## Hints

<details><summary>Hint 1 — approach</summary>
DFS or BFS from the given node, keeping a hashmap from original node → cloned node so cycles don't cause infinite recursion.
</details>

<details><summary>Hint 2 — neighbor order</summary>
When you create a clone, attach its cloned neighbors by recursing on each original neighbor. The hashmap ensures each original maps to exactly one clone.
</details>
