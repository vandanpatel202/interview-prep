# 03. Counting Bits

- **LeetCode:** [#338](https://leetcode.com/problems/counting-bits/)
- **Difficulty:** Easy
- **Pattern:** Bit Manipulation
- **Target:** Time O(n), Space O(1) extra (output excluded)

## Problem

Given an integer `n`, return an array `ans` of length `n + 1` such that for each `i` (`0 <= i <= n`), `ans[i]` is the number of 1's in the binary representation of `i`.

## Constraints

- `0 <= n <= 10^5`

## Examples

### Example 1
```
Input:  n = 2
Output: [0,1,1]
Explanation: 0 -> 0, 1 -> 1, 2 -> 10
```

### Example 2
```
Input:  n = 5
Output: [0,1,1,2,1,2]
Explanation: 0 -> 0, 1 -> 1, 2 -> 10, 3 -> 11, 4 -> 100, 5 -> 101
```

### Example 3
```
Input:  n = 0
Output: [0]
```

## Hints

<details><summary>Hint 1 — DP relation</summary>
`ans[i] = ans[i >> 1] + (i & 1)` — drop the low bit then add it back.
</details>

<details><summary>Hint 2 — alternative DP</summary>
`ans[i] = ans[i & (i - 1)] + 1` — clear the lowest set bit and add one.
</details>
