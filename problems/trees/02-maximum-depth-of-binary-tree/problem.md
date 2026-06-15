# 02. Maximum Depth of Binary Tree

- **LeetCode:** [#104](https://leetcode.com/problems/maximum-depth-of-binary-tree/)
- **Difficulty:** Easy
- **Pattern:** Trees
- **Target:** Time O(n), Space O(h)

## Problem

Given the `root` of a binary tree, return its **maximum depth** — the number of nodes along the longest path from the root down to the farthest leaf.

## Constraints

- The number of nodes in the tree is in the range `[0, 10^4]`.
- `-100 <= Node.val <= 100`

## Examples

### Example 1
```
Input:  root = [3,9,20,null,null,15,7]
Output: 3
```

### Example 2
```
Input:  root = [1,null,2]
Output: 2
```

### Example 3
```
Input:  root = []
Output: 0
```

## Hints

<details><summary>Hint 1 — recursion</summary>
Depth of a node = 1 + max(depth(left), depth(right)). Base case: None → 0.
</details>

<details><summary>Hint 2 — BFS</summary>
A level-order traversal counts levels directly.
</details>
