# 05. Copy List with Random Pointer

- **LeetCode:** [#138](https://leetcode.com/problems/copy-list-with-random-pointer/)
- **Difficulty:** Medium
- **Pattern:** Linked List
- **Target:** Time O(n), Space O(n) (or O(1) extra with interleaving trick)

## Problem

A linked list of length `n` is given such that each node contains an additional
random pointer, which could point to any node in the list, or `null`. Construct
a **deep copy** of the list. The copy should consist of exactly `n` brand-new
nodes, where each new node has its `val` set to the value of its corresponding
original node. Both the `next` and `random` pointer of the new nodes should
point to new nodes in the copied list such that the pointers in the original
list and copied list represent the same list state. **None of the pointers in
the new list should point to nodes in the original list.**

Return the head of the copied linked list.

## Constraints

- `0 <= n <= 1000`
- `-10^4 <= Node.val <= 10^4`
- `Node.random` is `null` or pointing to some node in the linked list.

## Examples

### Example 1
```
Input:  head = [[7,null],[13,0],[11,4],[10,2],[1,0]]
Output: [[7,null],[13,0],[11,4],[10,2],[1,0]]
```

### Example 2
```
Input:  head = [[1,1],[2,1]]
Output: [[1,1],[2,1]]
```

### Example 3
```
Input:  head = []
Output: []
```

## Hints

<details><summary>Hint 1 — hashmap</summary>
First pass: walk the list and build a map from `original_node -> new_node`.
Second pass: wire `next` and `random` on the new nodes using the map.
</details>

<details><summary>Hint 2 — O(1) extra space</summary>
Interleave clones inline: `A -> A' -> B -> B' -> ...`. Set `A'.random = A.random.next`,
then unweave back into two separate lists.
</details>
