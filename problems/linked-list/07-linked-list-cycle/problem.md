# 07. Linked List Cycle

- **LeetCode:** [#141](https://leetcode.com/problems/linked-list-cycle/)
- **Difficulty:** Easy
- **Pattern:** Linked List
- **Target:** Time O(n), Space O(1)

## Problem

Given `head`, the head of a linked list, determine if the linked list has a
cycle in it. There is a cycle in a linked list if there is some node in the
list that can be reached again by continuously following the `next` pointer.

Return `true` if there is a cycle in the linked list. Otherwise, return `false`.

## Constraints

- The number of the nodes in the list is in the range `[0, 10^4]`.
- `-10^5 <= Node.val <= 10^5`
- `pos` is `-1` or a valid index in the linked-list.

## Examples

### Example 1
```
Input:  head = [3,2,0,-4], pos = 1
Output: true
Explanation: There is a cycle in the linked list, where the tail connects to the 1st node (0-indexed).
```

### Example 2
```
Input:  head = [1,2], pos = 0
Output: true
```

### Example 3
```
Input:  head = [1], pos = -1
Output: false
```

## Hints

<details><summary>Hint 1 — Floyd's tortoise and hare</summary>
Move one pointer one step at a time, the other two steps. If they ever meet,
there's a cycle. If the fast pointer hits `None`, there isn't.
</details>

<details><summary>Hint 2 — why it works</summary>
If there's a cycle, the fast pointer gains one step on the slow pointer each
iteration inside the loop, so it must eventually catch up.
</details>
