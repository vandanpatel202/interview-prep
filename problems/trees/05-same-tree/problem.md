# 05. Same Tree

- **LeetCode:** [#100](https://leetcode.com/problems/same-tree/)
- **Difficulty:** Easy
- **Pattern:** Trees
- **Target:** Time O(n), Space O(h)

## Problem

Given the roots of two binary trees `p` and `q`, return `true` if they are the **same** tree — structurally identical and with the same node values.

## Constraints

- The number of nodes in each tree is in the range `[0, 100]`.
- `-10^4 <= Node.val <= 10^4`

## Examples

### Example 1
```
Input:  p = [1,2,3], q = [1,2,3]
Output: true
```

### Example 2
```
Input:  p = [1,2], q = [1,null,2]
Output: false
```

### Example 3
```
Input:  p = [1,2,1], q = [1,1,2]
Output: false
```

## Hints

<details><summary>Hint 1 — recursion</summary>
At each step compare current vals and recurse on left/left and right/right.
</details>

<details><summary>Hint 2 — base cases</summary>
Both None → equal. Exactly one None → not equal. Different val → not equal.
</details>
