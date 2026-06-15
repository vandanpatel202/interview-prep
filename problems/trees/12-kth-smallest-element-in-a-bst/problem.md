# 12. Kth Smallest Element in a BST

- **LeetCode:** [#230](https://leetcode.com/problems/kth-smallest-element-in-a-bst/)
- **Difficulty:** Medium
- **Pattern:** Trees
- **Target:** Time O(h + k), Space O(h)

## Problem

Given the `root` of a binary search tree and an integer `k`, return the **kth smallest** value (1-indexed) in the tree.

## Constraints

- The number of nodes is `n`, where `1 <= k <= n <= 10^4`.
- `0 <= Node.val <= 10^4`

## Examples

### Example 1
```
Input:  root = [3,1,4,null,2], k = 1
Output: 1
```

### Example 2
```
Input:  root = [5,3,6,2,4,null,null,1], k = 3
Output: 3
```

### Example 3
```
Input:  root = [1], k = 1
Output: 1
```

## Hints

<details><summary>Hint 1 — inorder yields sorted</summary>
An inorder traversal of a BST visits values in increasing order; stop at the kth.
</details>

<details><summary>Hint 2 — iterative stack</summary>
Use an explicit stack to push lefts, pop, decrement k, then move right. Early exit when k hits 0.
</details>
