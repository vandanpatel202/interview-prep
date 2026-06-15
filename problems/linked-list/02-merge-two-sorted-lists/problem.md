# 02. Merge Two Sorted Lists

- **LeetCode:** [#21](https://leetcode.com/problems/merge-two-sorted-lists/)
- **Difficulty:** Easy
- **Pattern:** Linked List
- **Target:** Time O(n + m), Space O(1)

## Problem

You are given the heads of two sorted linked lists `list1` and `list2`. Merge the two lists into one **sorted** list by splicing together the nodes of the first two lists. Return the head of the merged list.

## Constraints

- The number of nodes in both lists is in the range `[0, 50]`.
- `-100 <= Node.val <= 100`
- Both `list1` and `list2` are sorted in **non-decreasing** order.

## Examples

### Example 1
```
Input:  list1 = [1,2,4], list2 = [1,3,4]
Output: [1,1,2,3,4,4]
```

### Example 2
```
Input:  list1 = [], list2 = []
Output: []
```

### Example 3
```
Input:  list1 = [], list2 = [0]
Output: [0]
```

## Hints

<details><summary>Hint 1 — dummy head</summary>
Allocate a dummy node and a `tail` pointer. At each step, append the smaller of
`list1.val` / `list2.val` and advance. When one list runs out, attach the rest of the other.
</details>

<details><summary>Hint 2 — splice, don't copy</summary>
You don't need to allocate new nodes — re-link the existing ones in place.
</details>
