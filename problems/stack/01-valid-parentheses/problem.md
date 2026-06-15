# 01. Valid Parentheses

- **LeetCode:** [#20](https://leetcode.com/problems/valid-parentheses/)
- **Difficulty:** Easy
- **Pattern:** Stack
- **Target:** Time O(n), Space O(n)

## Problem

Given a string `s` containing just the characters `'('`, `')'`, `'{'`, `'}'`, `'['` and `']'`, determine if the input string is valid. An input string is valid if:

1. Open brackets must be closed by the same type of brackets.
2. Open brackets must be closed in the correct order.
3. Every close bracket has a corresponding open bracket of the same type.

## Constraints

- `1 <= s.length <= 10^4`
- `s` consists of parentheses only `'()[]{}'`.

## Examples

### Example 1
```
Input:  s = "()"
Output: true
```

### Example 2
```
Input:  s = "()[]{}"
Output: true
```

### Example 3
```
Input:  s = "(]"
Output: false
```

## Hints

<details><summary>Hint 1 — approach</summary>
Scan left to right. When you see an opener, remember it; when you see a closer, it must match the most recent unmatched opener.
</details>

<details><summary>Hint 2 — data structure</summary>
A stack of openers gives you LIFO matching. The string is valid iff every closer matches the top and the stack is empty at the end.
</details>
