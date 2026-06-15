# 06. Subtree of Another Tree

- **LeetCode:** [#572](https://leetcode.com/problems/subtree-of-another-tree/)
- **Difficulty:** Easy
- **Pattern:** Trees
- **Target:** Time O(m·n), Space O(h)

## Problem

Given the roots of two binary trees `root` and `subRoot`, return `true` if there is a subtree of `root` with the same structure and node values as `subRoot`.

## Constraints

- Nodes in `root`: `[1, 2000]`. Nodes in `subRoot`: `[1, 1000]`.
- `-10^4 <= Node.val <= 10^4`

## Examples

### Example 1
```
Input:  root = [3,4,5,1,2], subRoot = [4,1,2]
Output: true
```

### Example 2
```
Input:  root = [3,4,5,1,2,null,null,null,null,0], subRoot = [4,1,2]
Output: false
```

### Example 3
```
Input:  root = [1,1], subRoot = [1]
Output: true
```

## Hints

<details><summary>Hint 1 — combine two recursions</summary>
Reuse "same tree" as a helper. Walk `root` and at each node, check if its subtree matches `subRoot`.
</details>

<details><summary>Hint 2 — serialization trick</summary>
You can also serialize both trees with explicit nulls and check substring containment.
</details>
