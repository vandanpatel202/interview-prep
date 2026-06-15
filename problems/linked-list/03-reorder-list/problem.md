# 03. Reorder List

- **LeetCode:** [#143](https://leetcode.com/problems/reorder-list/)
- **Difficulty:** Medium
- **Pattern:** Linked List
- **Target:** Time O(n), Space O(1)

## Problem

You are given the head of a singly linked list `L0 -> L1 -> ... -> Ln-1 -> Ln`. Reorder the list in place to: `L0 -> Ln -> L1 -> Ln-1 -> L2 -> Ln-2 -> ...`

You may not modify the values in the list's nodes — only the nodes themselves may be changed.

## Constraints

- The number of nodes is in the range `[1, 5 * 10^4]`.
- `1 <= Node.val <= 1000`

## Examples

### Example 1
```
Input:  head = [1,2,3,4]
Output: [1,4,2,3]
```

### Example 2
```
Input:  head = [1,2,3,4,5]
Output: [1,5,2,4,3]
```

### Example 3
```
Input:  head = [1]
Output: [1]
```

## Hints

<details><summary>Hint 1 — three phases</summary>
1. Find the middle with slow/fast pointers.
2. Reverse the second half.
3. Interleave-merge the two halves.
</details>

<details><summary>Hint 2 — split cleanly</summary>
After finding the middle, break the list into two pieces (set `slow.next = None`)
before you reverse the second half — otherwise you'll end up with a cycle.
</details>
