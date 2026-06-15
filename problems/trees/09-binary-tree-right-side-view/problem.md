# 09. Binary Tree Right Side View

- **LeetCode:** [#199](https://leetcode.com/problems/binary-tree-right-side-view/)
- **Difficulty:** Medium
- **Pattern:** Trees
- **Target:** Time O(n), Space O(n)

## Problem

Given the `root` of a binary tree, imagine yourself standing on its right side. Return the values of the nodes you would see, ordered from top to bottom.

## Constraints

- The number of nodes is in `[0, 100]`.
- `-100 <= Node.val <= 100`

## Examples

### Example 1
```
Input:  root = [1,2,3,null,5,null,4]
Output: [1,3,4]
```

### Example 2
```
Input:  root = [1,null,3]
Output: [1,3]
```

### Example 3
```
Input:  root = []
Output: []
```

## Hints

<details><summary>Hint 1 — last per level</summary>
The right side view is the last node of each level in a BFS.
</details>

<details><summary>Hint 2 — DFS right-first</summary>
DFS visiting right before left; record the value the first time you reach each depth.
</details>
