# 07. Find Median from Data Stream

- **LeetCode:** [#295](https://leetcode.com/problems/find-median-from-data-stream/)
- **Difficulty:** Hard
- **Pattern:** Heap / Priority Queue
- **Target:** `addNum` O(log n), `findMedian` O(1), Space O(n)

## Problem

The **median** is the middle value in an ordered integer list. If the size of the list is even, there is no middle value, and the median is the mean of the two middle values.

Implement the `MedianFinder` class:
- `MedianFinder()` initializes the `MedianFinder` object.
- `void addNum(int num)` adds the integer `num` from the data stream to the data structure.
- `double findMedian()` returns the median of all elements so far. Answers within `10^-5` of the actual answer are accepted.

## Constraints

- `-10^5 <= num <= 10^5`
- There will be at least one element in the data structure before calling `findMedian`.
- At most `5 * 10^4` calls in total to `addNum` and `findMedian`.

## Examples

### Example 1
```
Input:
  ["MedianFinder", "addNum", "addNum", "findMedian", "addNum", "findMedian"]
  [[], [1], [2], [], [3], []]
Output:
  [null, null, null, 1.5, null, 2.0]
```

### Example 2
```
Input:
  ["MedianFinder", "addNum", "findMedian"]
  [[], [7], []]
Output:
  [null, null, 7.0]
```

### Example 3
```
Input:
  ["MedianFinder", "addNum", "addNum", "addNum", "addNum", "findMedian"]
  [[], [4], [1], [3], [2], []]
Output:
  [null, null, null, null, null, 2.5]
```

## Hints

<details><summary>Hint 1 — two heaps</summary>
Maintain a max-heap `lo` for the smaller half and a min-heap `hi` for the larger half. Keep their sizes balanced within 1.
</details>

<details><summary>Hint 2 — median read</summary>
If sizes differ, the median is the top of the larger heap. If equal, average the two tops.
</details>
