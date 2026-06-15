# 11. Validate Binary Search Tree

- **LeetCode:** [#98](https://leetcode.com/problems/validate-binary-search-tree/)
- **Difficulty:** Medium
- **Pattern:** Trees
- **Target:** Time O(n), Space O(h)

## Problem

Given the `root` of a binary tree, determine if it is a valid **binary search tree**: the left subtree of any node contains only nodes with strictly smaller values, the right subtree only strictly greater, and both subtrees must themselves be BSTs.

## Constraints

- The number of nodes is in `[1, 10^4]`.
- `-2^31 <= Node.val <= 2^31 - 1`

## Examples

### Example 1
```
Input:  root = [2,1,3]
Output: true
```

### Example 2
```
Input:  root = [5,1,4,null,null,3,6]
Output: false
```

### Example 3
```
Input:  root = [1]
Output: true
```

## Hints

<details><summary>Hint 1 — bounds, not just parent</summary>
A node's value must be > all ancestors it's right-of and < all ancestors it's left-of. Track (low, high) bounds in recursion.
</details>

<details><summary>Hint 2 — inorder is sorted</summary>
Alternatively: an inorder traversal of a valid BST is strictly increasing.
</details>
