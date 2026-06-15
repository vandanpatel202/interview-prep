# 08. Binary Tree Level Order Traversal

- **LeetCode:** [#102](https://leetcode.com/problems/binary-tree-level-order-traversal/)
- **Difficulty:** Medium
- **Pattern:** Trees
- **Target:** Time O(n), Space O(n)

## Problem

Given the `root` of a binary tree, return its **level-order traversal** — a list of lists, each inner list holding the values of one level from left to right.

## Constraints

- The number of nodes is in `[0, 2000]`.
- `-1000 <= Node.val <= 1000`

## Examples

### Example 1
```
Input:  root = [3,9,20,null,null,15,7]
Output: [[3],[9,20],[15,7]]
```

### Example 2
```
Input:  root = [1]
Output: [[1]]
```

### Example 3
```
Input:  root = []
Output: []
```

## Hints

<details><summary>Hint 1 — BFS</summary>
Use a queue. At each iteration, pop the entire current level before adding the next.
</details>

<details><summary>Hint 2 — level size snapshot</summary>
Record `len(queue)` at the start of each level to know how many to pop for that level.
</details>
