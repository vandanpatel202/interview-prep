# 11. Reverse Nodes in k-Group

- **LeetCode:** [#25](https://leetcode.com/problems/reverse-nodes-in-k-group/)
- **Difficulty:** Hard
- **Pattern:** Linked List
- **Target:** Time O(n), Space O(1)

## Problem

Given the head of a linked list, reverse the nodes of the list `k` at a time,
and return the modified list. `k` is a positive integer and is less than or
equal to the length of the linked list. If the number of nodes is not a
multiple of `k`, then the left-out nodes at the end should remain as is.

You may not alter the values in the list's nodes — only the nodes themselves
may be changed.

## Constraints

- The number of nodes is `n`, where `1 <= n <= 5000`.
- `0 <= Node.val <= 1000`
- `1 <= k <= n`

## Examples

### Example 1
```
Input:  head = [1,2,3,4,5], k = 2
Output: [2,1,4,3,5]
```

### Example 2
```
Input:  head = [1,2,3,4,5], k = 3
Output: [3,2,1,4,5]
```

### Example 3
```
Input:  head = [1,2,3,4,5], k = 1
Output: [1,2,3,4,5]
```

## Hints

<details><summary>Hint 1 — count before you reverse</summary>
Walk `k` nodes ahead first. If you ran out of nodes, the tail group stays as is.
Otherwise reverse exactly `k` nodes, then recurse / loop on the rest.
</details>

<details><summary>Hint 2 — splice cleanly</summary>
After reversing a group, the original head of the group becomes its tail.
Connect that tail to the result of processing the remainder of the list.
</details>
