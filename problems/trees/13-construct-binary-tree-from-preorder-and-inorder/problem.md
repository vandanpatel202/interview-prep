# 13. Construct Binary Tree from Preorder and Inorder Traversal

- **LeetCode:** [#105](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/)
- **Difficulty:** Medium
- **Pattern:** Trees
- **Target:** Time O(n), Space O(n)

## Problem

Given two integer arrays `preorder` and `inorder` representing the preorder and inorder traversals of a binary tree with unique values, construct and return the tree.

## Constraints

- `1 <= preorder.length == inorder.length <= 3000`
- `-3000 <= preorder[i], inorder[i] <= 3000`
- `preorder` and `inorder` consist of unique values.
- Each value of `inorder` also appears in `preorder`.

## Examples

### Example 1
```
Input:  preorder = [3,9,20,15,7], inorder = [9,3,15,20,7]
Output: [3,9,20,null,null,15,7]
```

### Example 2
```
Input:  preorder = [-1], inorder = [-1]
Output: [-1]
```

### Example 3
```
Input:  preorder = [1,2], inorder = [2,1]
Output: [1,2]
```

## Hints

<details><summary>Hint 1 — preorder gives the root</summary>
The first element of `preorder` is always the root of the current subtree. Find it in `inorder` to split into left/right halves.
</details>

<details><summary>Hint 2 — speed up the lookup</summary>
Build a hashmap value → index in inorder so each recursive split is O(1).
</details>
