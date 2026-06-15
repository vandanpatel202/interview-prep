# 03. Diameter of Binary Tree

- **LeetCode:** [#543](https://leetcode.com/problems/diameter-of-binary-tree/)
- **Difficulty:** Easy
- **Pattern:** Trees
- **Target:** Time O(n), Space O(h)

## Problem

Given the `root` of a binary tree, return the length of the **diameter** — the length (in edges) of the longest path between any two nodes. The path need not pass through the root.

## Constraints

- The number of nodes in the tree is in the range `[1, 10^4]`.
- `-100 <= Node.val <= 100`

## Examples

### Example 1
```
Input:  root = [1,2,3,4,5]
Output: 3
```

### Example 2
```
Input:  root = [1,2]
Output: 1
```

### Example 3
```
Input:  root = [1]
Output: 0
```

## Hints

<details><summary>Hint 1 — at each node</summary>
The longest path through a node = depth(left) + depth(right). Track the max as you recurse.
</details>

<details><summary>Hint 2 — return vs update</summary>
Recursive helper returns depth; meanwhile updates an outer variable holding the best diameter seen.
</details>
