# 10. Count Good Nodes in Binary Tree

- **LeetCode:** [#1448](https://leetcode.com/problems/count-good-nodes-in-binary-tree/)
- **Difficulty:** Medium
- **Pattern:** Trees
- **Target:** Time O(n), Space O(h)

## Problem

A node `X` in a binary tree is **good** if every node on the path from the root to `X` has a value less than or equal to `X.val`. Given the root, return the number of good nodes.

## Constraints

- The number of nodes is in `[1, 10^5]`.
- Each `Node.val` is in `[-10^4, 10^4]`.

## Examples

### Example 1
```
Input:  root = [3,1,4,3,null,1,5]
Output: 4
```

### Example 2
```
Input:  root = [3,3,null,4,2]
Output: 3
```

### Example 3
```
Input:  root = [1]
Output: 1
```

## Hints

<details><summary>Hint 1 — carry max-so-far</summary>
DFS passing the maximum value seen on the path. A node is good iff its value >= that max.
</details>

<details><summary>Hint 2 — update max as you descend</summary>
When recursing into children, pass `max(current_max, node.val)`.
</details>
