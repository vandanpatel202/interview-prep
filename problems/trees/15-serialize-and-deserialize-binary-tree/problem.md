# 15. Serialize and Deserialize Binary Tree

- **LeetCode:** [#297](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/)
- **Difficulty:** Hard
- **Pattern:** Trees
- **Target:** Time O(n), Space O(n)

## Problem

Design an algorithm to **serialize** a binary tree to a string and **deserialize** that string back into the same tree. The format is up to you, but `serialize` and `deserialize` must be inverses.

## Constraints

- The number of nodes is in `[0, 10^4]`.
- `-1000 <= Node.val <= 1000`

## Examples

### Example 1
```
Input:  root = [1,2,3,null,null,4,5]
Output: [1,2,3,null,null,4,5]
```

### Example 2
```
Input:  root = []
Output: []
```

### Example 3
```
Input:  root = [1]
Output: [1]
```

## Hints

<details><summary>Hint 1 — preorder with nulls</summary>
A preorder DFS that emits a sentinel (e.g. "#") for None is enough; deserialize by consuming the tokens.
</details>

<details><summary>Hint 2 — iterator on tokens</summary>
After splitting the string, pass an iterator so each recursive deserialize call consumes the next token in order.
</details>
