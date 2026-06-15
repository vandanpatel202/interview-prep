# 07. Largest Rectangle in Histogram

- **LeetCode:** [#84](https://leetcode.com/problems/largest-rectangle-in-histogram/)
- **Difficulty:** Hard
- **Pattern:** Monotonic Stack
- **Target:** Time O(n), Space O(n)

## Problem

Given an array of integers `heights` representing the histogram's bar height where the width of each bar is `1`, return **the area of the largest rectangle** in the histogram.

## Constraints

- `1 <= heights.length <= 10^5`
- `0 <= heights[i] <= 10^4`

## Examples

### Example 1
```
Input:  heights = [2,1,5,6,2,3]
Output: 10
Explanation: The largest rectangle has height 5 and spans bars [5,6], area = 5 * 2 = 10.
```

### Example 2
```
Input:  heights = [2,4]
Output: 4
```

### Example 3
```
Input:  heights = [2,1,2]
Output: 3
Explanation: The bar of height 1 can extend over all 3 columns.
```

## Hints

<details><summary>Hint 1 — approach</summary>
For each bar, the largest rectangle using it as the limiting height extends left and right until a shorter bar. Brute force is O(n^2); a monotonic stack reduces it to O(n).
</details>

<details><summary>Hint 2 — stack</summary>
Keep a stack of indices of increasing heights. When a new bar is shorter than the top, pop and compute area: width is bounded by the new index on the right and the previous stack entry on the left.
</details>
