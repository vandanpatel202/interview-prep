# 07. Lowest Common Ancestor of a BST

- **LeetCode:** [#235](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/)
- **Difficulty:** Medium
- **Pattern:** Trees
- **Target:** Time O(h), Space O(1) iterative

## Problem

Given a BST and two nodes `p` and `q`, return their **lowest common ancestor** — the deepest node having both as descendants (a node is a descendant of itself).

## Constraints

- The number of nodes is in `[2, 10^5]`.
- All `Node.val` are unique.
- `p != q`; both exist in the BST.

## Examples

### Example 1
```
Input:  root = [6,2,8,0,4,7,9,null,null,3,5], p = 2, q = 8
Output: 6
```

### Example 2
```
Input:  root = [6,2,8,0,4,7,9,null,null,3,5], p = 2, q = 4
Output: 2
```

### Example 3
```
Input:  root = [2,1], p = 2, q = 1
Output: 2
```

## Hints

<details><summary>Hint 1 — exploit BST ordering</summary>
If both p and q are less than current → go left. If both greater → go right. Otherwise current is the split point — return it.
</details>

<details><summary>Hint 2 — iterative</summary>
Because the choice at each node is deterministic, the loop needs no stack and runs O(h).
</details>
