# 14. Binary Tree Maximum Path Sum

- **LeetCode:** [#124](https://leetcode.com/problems/binary-tree-maximum-path-sum/)
- **Difficulty:** Hard
- **Pattern:** Trees
- **Target:** Time O(n), Space O(h)

## Problem

A **path** in a binary tree is any sequence of nodes connected by edges, each node appearing at most once, and not required to pass through the root. Given a root, return the maximum sum of values on any path.

## Constraints

- The number of nodes is in `[1, 3 * 10^4]`.
- `-1000 <= Node.val <= 1000`

## Examples

### Example 1
```
Input:  root = [1,2,3]
Output: 6
```

### Example 2
```
Input:  root = [-10,9,20,null,null,15,7]
Output: 42
```

### Example 3
```
Input:  root = [-3]
Output: -3
```

## Hints

<details><summary>Hint 1 — two values per node</summary>
At each node compute (a) the best downward path you can extend up (max one child branch), and (b) the best path through this node (left + node + right) — track the latter globally.
</details>

<details><summary>Hint 2 — clamp negatives</summary>
A negative branch contribution should be treated as 0 — don't include it.
</details>
