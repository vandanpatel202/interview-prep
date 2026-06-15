# 04. Balanced Binary Tree

- **LeetCode:** [#110](https://leetcode.com/problems/balanced-binary-tree/)
- **Difficulty:** Easy
- **Pattern:** Trees
- **Target:** Time O(n), Space O(h)

## Problem

Given a binary tree, determine if it is **height-balanced** — a tree where the depths of the two subtrees of every node differ by at most one.

## Constraints

- The number of nodes in the tree is in the range `[0, 5000]`.
- `-10^4 <= Node.val <= 10^4`

## Examples

### Example 1
```
Input:  root = [3,9,20,null,null,15,7]
Output: true
```

### Example 2
```
Input:  root = [1,2,2,3,3,null,null,4,4]
Output: false
```

### Example 3
```
Input:  root = []
Output: true
```

## Hints

<details><summary>Hint 1 — combine height + check</summary>
A recursion can return both the height and a "balanced" flag. Use a sentinel (e.g. -1) to mean "unbalanced".
</details>

<details><summary>Hint 2 — early exit</summary>
Once a subtree is unbalanced, propagate failure up without further work.
</details>
