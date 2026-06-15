# 01. Kth Largest Element in a Stream

- **LeetCode:** [#703](https://leetcode.com/problems/kth-largest-element-in-a-stream/)
- **Difficulty:** Easy
- **Pattern:** Heap / Priority Queue
- **Target:** Time O(log k) per `add`, Space O(k)

## Problem

Design a class to find the **k-th largest element** in a stream. Note that it is the k-th largest element in sorted order, not the k-th distinct element.

Implement `KthLargest`:
- `KthLargest(int k, int[] nums)` initializes the object with the integer `k` and the stream of integers `nums`.
- `int add(int val)` appends the integer `val` to the stream and returns the element representing the k-th largest element in the stream.

## Constraints

- `1 <= k <= 10^4`
- `0 <= nums.length <= 10^4`
- `-10^4 <= nums[i] <= 10^4`
- `-10^4 <= val <= 10^4`
- At most `10^4` calls will be made to `add`.
- It is guaranteed there will be at least `k` elements in the array when you search for the k-th element.

## Examples

### Example 1
```
Input:
  ["KthLargest", "add", "add", "add", "add", "add"]
  [[3, [4, 5, 8, 2]], [3], [5], [10], [9], [4]]
Output:
  [null, 4, 5, 5, 8, 8]
```

### Example 2
```
Input:
  ["KthLargest", "add"]
  [[1, []], [-3]]
Output:
  [null, -3]
```

## Hints

<details><summary>Hint 1 — approach</summary>
Maintain a min-heap of size exactly `k`. The root is always the k-th largest seen so far.
</details>

<details><summary>Hint 2 — data structure</summary>
On each `add`, push to the heap; if size exceeds `k`, pop the smallest. Then return `heap[0]`.
</details>
