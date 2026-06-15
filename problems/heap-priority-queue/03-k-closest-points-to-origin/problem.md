# 03. K Closest Points to Origin

- **LeetCode:** [#973](https://leetcode.com/problems/k-closest-points-to-origin/)
- **Difficulty:** Medium
- **Pattern:** Heap / Priority Queue
- **Target:** Time O(n log k), Space O(k)

## Problem

Given an array of `points` where `points[i] = [xi, yi]` represents a point on the X-Y plane and an integer `k`, return the `k` closest points to the origin `(0, 0)`.

The distance between two points on the X-Y plane is the Euclidean distance (i.e., `sqrt((x1 - x2)^2 + (y1 - y2)^2)`).

You may return the answer in **any order**. The answer is guaranteed to be unique (except for the order it is in).

## Constraints

- `1 <= k <= points.length <= 10^4`
- `-10^4 <= xi, yi <= 10^4`

## Examples

### Example 1
```
Input:  points = [[1,3],[-2,2]], k = 1
Output: [[-2,2]]
Explanation: sqrt(10) > sqrt(8), so [-2,2] is closer.
```

### Example 2
```
Input:  points = [[3,3],[5,-1],[-2,4]], k = 2
Output: [[3,3],[-2,4]]   (or [[-2,4],[3,3]])
```

### Example 3
```
Input:  points = [[0,1],[1,0]], k = 2
Output: [[0,1],[1,0]]
```

## Hints

<details><summary>Hint 1 — approach</summary>
You only need to compare squared distances — skip the sqrt.
</details>

<details><summary>Hint 2 — data structure</summary>
A max-heap of size `k` keyed by squared distance keeps the k smallest seen so far. Or use quickselect for O(n) average.
</details>
