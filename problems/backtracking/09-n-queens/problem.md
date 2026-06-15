# 09. N-Queens

- **LeetCode:** [#51](https://leetcode.com/problems/n-queens/)
- **Difficulty:** Hard
- **Pattern:** Backtracking
- **Target:** Time O(n!), Space O(n)

## Problem

The **n-queens** puzzle is the problem of placing `n` queens on an `n x n` chessboard such that no two queens attack each other.

Given an integer `n`, return all distinct solutions to the **n-queens puzzle**. You may return the answer in any order.

Each solution contains a distinct board configuration of the n-queens' placement, where `'Q'` and `'.'` both indicate a queen and an empty space, respectively.

## Constraints

- `1 <= n <= 9`

## Examples

### Example 1
```
Input:  n = 4
Output: [[".Q..","...Q","Q...","..Q."],
         ["..Q.","Q...","...Q",".Q.."]]
```

### Example 2
```
Input:  n = 1
Output: [["Q"]]
```

### Example 3
```
Input:  n = 2
Output: []
```

## Hints

<details><summary>Hint 1 — approach</summary>
Place one queen per row. For row `r`, try each column `c` not already used; a column is safe if no prior queen shares its column, its `r - c` diagonal, or its `r + c` anti-diagonal. Track three sets.
</details>

<details><summary>Hint 2 — building output</summary>
Maintain `queens[r] = c` as you recurse. When `r == n`, build the board as a list of strings: each row is `'.' * c + 'Q' + '.' * (n - c - 1)`. Inner row order matters (top to bottom); column placement within a row is fixed by the queen's column.
</details>
