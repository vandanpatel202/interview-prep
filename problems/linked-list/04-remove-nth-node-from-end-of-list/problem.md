# 04. Remove Nth Node From End of List

- **LeetCode:** [#19](https://leetcode.com/problems/remove-nth-node-from-end-of-list/)
- **Difficulty:** Medium
- **Pattern:** Linked List
- **Target:** Time O(n), Space O(1)

## Problem

Given the `head` of a linked list, remove the `n`-th node from the end of the list and return its head.

## Constraints

- The number of nodes is `sz`, where `1 <= sz <= 30`.
- `0 <= Node.val <= 100`
- `1 <= n <= sz`

## Examples

### Example 1
```
Input:  head = [1,2,3,4,5], n = 2
Output: [1,2,3,5]
```

### Example 2
```
Input:  head = [1], n = 1
Output: []
```

### Example 3
```
Input:  head = [1,2], n = 1
Output: [1]
```

## Hints

<details><summary>Hint 1 — gap of n</summary>
Use two pointers. Move `fast` `n` steps ahead first, then advance both together
until `fast` hits the end. `slow` now points at the node *before* the one to remove.
</details>

<details><summary>Hint 2 — dummy head</summary>
Use a dummy node before `head` so you can uniformly handle the case where you
need to remove the actual head.
</details>
