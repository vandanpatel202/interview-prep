# 08. Valid Parenthesis String

- **LeetCode:** [#678](https://leetcode.com/problems/valid-parenthesis-string/)
- **Difficulty:** Medium
- **Pattern:** Greedy
- **Target:** Time O(n), Space O(1)

## Problem

Given a string `s` containing only three types of characters: `'('`, `')'` and `'*'`, return `true` if `s` is valid. The following rules define a valid string:

- Any left parenthesis `'('` must have a matching right parenthesis `')'`.
- Any right parenthesis `')'` must have a matching left parenthesis `'('`.
- Left parenthesis `'('` must go before the corresponding right parenthesis `')'`.
- `'*'` could be treated as a single right parenthesis, a single left parenthesis, or an empty string `""`.

## Constraints

- `1 <= s.length <= 100`
- `s[i]` is `'('`, `')'`, or `'*'`.

## Examples

### Example 1
```
Input:  s = "()"
Output: true
```

### Example 2
```
Input:  s = "(*)"
Output: true
```

### Example 3
```
Input:  s = "(*))"
Output: true
```

## Hints

<details><summary>Hint 1 — range of opens</summary>
Track an interval `[lo, hi]` of possible open-paren counts. `'('` adds 1 to both; `')'` subtracts 1 from both; `'*'` widens the interval by 1 in each direction.
</details>

<details><summary>Hint 2 — pruning</summary>
If `hi` ever goes negative, there are too many `')'`. Clamp `lo` to 0 (can't be negative). At the end, `lo == 0` means a valid configuration exists.
</details>
