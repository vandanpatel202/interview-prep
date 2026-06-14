# 04. Container With Most Water

- **LeetCode:** [#11](https://leetcode.com/problems/container-with-most-water/)
- **Difficulty:** Medium
- **Pattern:** Two Pointers (opposite ends)
- **Target:** Time O(n), Space O(1)

## Problem

You are given an integer array `height` of length `n`. There are `n` vertical lines drawn such that the two endpoints of the `i`-th line are `(i, 0)` and `(i, height[i])`. Find two lines that together with the x-axis form a container, such that the container contains the **most water**. Return the maximum amount of water a container can store.

Note: you may **not** slant the container.

## Constraints

- `n == height.length`
- `2 <= n <= 10^5`
- `0 <= height[i] <= 10^4`

## Examples

### Example 1
```
Input:  height = [1,8,6,2,5,4,8,3,7]
Output: 49
Explanation: The lines at indices 1 and 8 form a container of area min(8,7) * (8-1) = 49.
```

### Example 2
```
Input:  height = [1,1]
Output: 1
```

## Hints

<details><summary>Hint 1 — what's the brute force?</summary>
Try every pair (i, j) and compute `min(height[i], height[j]) * (j - i)`. That's O(n²).
</details>

<details><summary>Hint 2 — two pointers, but which to move?</summary>
Start with the widest possible container — pointers at both ends. The width can only shrink as you move inward, so the only way to increase area is to increase the limiting height. The limit is the **shorter** of the two lines — so move the shorter one inward. Moving the taller one can never help.
</details>
