# 05. Trapping Rain Water

- **LeetCode:** [#42](https://leetcode.com/problems/trapping-rain-water/)
- **Difficulty:** **Hard**
- **Pattern:** Two Pointers (with running max on each side)
- **Target:** Time O(n), Space O(1) for the optimal two-pointer solution; an O(n) space prefix/suffix-max version is also acceptable.

## Problem

Given `n` non-negative integers representing an elevation map where the width of each bar is `1`, compute how much water it can trap after raining.

## Constraints

- `n == height.length`
- `1 <= n <= 2 * 10^4`
- `0 <= height[i] <= 10^5`

## Examples

### Example 1
```
Input:  height = [0,1,0,2,1,0,1,3,2,1,2,1]
Output: 6
```

### Example 2
```
Input:  height = [4,2,0,3,2,5]
Output: 9
```

## Hints

<details><summary>Hint 1 — what determines water at index i?</summary>
The water above index `i` is bounded by the tallest bar to its left and the tallest bar to its right:
`water[i] = max(0, min(maxLeft[i], maxRight[i]) - height[i])`
</details>

<details><summary>Hint 2 — O(n) space version</summary>
Build two prefix arrays: `maxLeft[i]` = max of height[0..i], `maxRight[i]` = max of height[i..n-1]. Sum the per-index water using the formula above.
</details>

<details><summary>Hint 3 — O(1) space, two-pointer trick</summary>
Maintain two running maxes, `leftMax` and `rightMax`, and two pointers. Always advance the side with the smaller running max — that side's bound is known to be the limiting one, so you can commit its water contribution and move on.
</details>
