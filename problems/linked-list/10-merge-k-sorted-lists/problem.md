# 10. Merge k Sorted Lists

- **LeetCode:** [#23](https://leetcode.com/problems/merge-k-sorted-lists/)
- **Difficulty:** Hard
- **Pattern:** Linked List
- **Target:** Time O(n log k), Space O(1) (or O(k) for the heap)

## Problem

You are given an array of `k` linked lists `lists`, where each linked list is
sorted in ascending order. Merge all the linked lists into one sorted linked
list and return it.

## Constraints

- `k == lists.length`
- `0 <= k <= 10^4`
- `0 <= lists[i].length <= 500`
- `-10^4 <= lists[i][j] <= 10^4`
- `lists[i]` is sorted in **ascending** order.
- The sum of `lists[i].length` will not exceed `10^4`.

## Examples

### Example 1
```
Input:  lists = [[1,4,5],[1,3,4],[2,6]]
Output: [1,1,2,3,4,4,5,6]
```

### Example 2
```
Input:  lists = []
Output: []
```

### Example 3
```
Input:  lists = [[]]
Output: []
```

## Hints

<details><summary>Hint 1 — min-heap</summary>
Push the head of each list into a min-heap keyed by value. Pop the smallest,
append it to the result, and push its `next` (if any) back into the heap.
</details>

<details><summary>Hint 2 — pairwise merge / divide and conquer</summary>
Repeatedly merge pairs of lists with the two-list merge routine. Each pass
halves the number of lists, giving O(n log k) total work.
</details>
