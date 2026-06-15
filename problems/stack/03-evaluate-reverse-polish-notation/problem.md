# 03. Evaluate Reverse Polish Notation

- **LeetCode:** [#150](https://leetcode.com/problems/evaluate-reverse-polish-notation/)
- **Difficulty:** Medium
- **Pattern:** Stack
- **Target:** Time O(n), Space O(n)

## Problem

You are given an array of strings `tokens` that represents an arithmetic expression in **Reverse Polish Notation**. Evaluate the expression and return an integer that represents its value.

Note that:

- The valid operators are `'+'`, `'-'`, `'*'`, and `'/'`.
- Each operand may be an integer or another expression.
- Division between two integers always **truncates toward zero**.
- There will not be any division by zero.
- The input represents a valid arithmetic expression in RPN.
- The answer and all the intermediate calculations fit in a 32-bit integer.

## Constraints

- `1 <= tokens.length <= 10^4`
- `tokens[i]` is either an operator `"+"`, `"-"`, `"*"`, `"/"`, or an integer in the range `[-200, 200]`.

## Examples

### Example 1
```
Input:  tokens = ["2","1","+","3","*"]
Output: 9
Explanation: ((2 + 1) * 3) = 9
```

### Example 2
```
Input:  tokens = ["4","13","5","/","+"]
Output: 6
Explanation: (4 + (13 / 5)) = 6
```

### Example 3
```
Input:  tokens = ["10","6","9","3","+","-11","*","/","*","17","+","5","+"]
Output: 22
```

## Hints

<details><summary>Hint 1 — approach</summary>
Scan tokens left to right. Numbers go on a stack; an operator pops the last two operands, computes, and pushes the result.
</details>

<details><summary>Hint 2 — gotcha</summary>
Python's `//` floors toward negative infinity, but the problem requires truncation toward zero. Use `int(a / b)` or handle the sign explicitly.
</details>
