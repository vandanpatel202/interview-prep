# 04. Generate Parentheses

- **LeetCode:** [#22](https://leetcode.com/problems/generate-parentheses/)
- **Difficulty:** Medium
- **Pattern:** Stack / Backtracking
- **Target:** Time O(4^n / sqrt(n)), Space O(4^n / sqrt(n))

## Problem

Given `n` pairs of parentheses, write a function to generate **all combinations of well-formed parentheses**.

## Constraints

- `1 <= n <= 8`

## Examples

### Example 1
```
Input:  n = 3
Output: ["((()))","(()())","(())()","()(())","()()()"]
```

### Example 2
```
Input:  n = 1
Output: ["()"]
```

### Example 3
```
Input:  n = 2
Output: ["(())","()()"]
```

## Hints

<details><summary>Hint 1 — approach</summary>
Build strings character by character. Track how many `(` and `)` you've placed; only branch when the next choice keeps the prefix valid.
</details>

<details><summary>Hint 2 — rules</summary>
You can add `(` while `open < n`, and `)` while `close < open`. Stop when length is `2n`.
</details>
