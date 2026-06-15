# 01. Reverse Linked List

- **LeetCode:** [#206](https://leetcode.com/problems/reverse-linked-list/)
- **Difficulty:** Easy
- **Pattern:** Linked List
- **Target:** Time O(n), Space O(1)

## Problem

Given the `head` of a singly linked list, reverse the list and return the **reversed list**.

## Constraints

- The number of nodes in the list is in the range `[0, 5000]`.
- `-5000 <= Node.val <= 5000`

## Examples

### Example 1
```
Input:  head = [1,2,3,4,5]
Output: [5,4,3,2,1]
```

### Example 2
```
Input:  head = [1,2]
Output: [2,1]
```

### Example 3
```
Input:  head = []
Output: []
```

## Hints

<details><summary>Hint 1 — iterative pointer flip</summary>
Walk through the list with three pointers: `prev`, `curr`, `next`. At each step,
flip `curr.next` to point back at `prev`, then advance.
</details>

<details><summary>Hint 2 — recursion</summary>
Recursively reverse the rest of the list, then make the current node's successor
point back at it. Be careful to null out `head.next` at the end.
</details>
