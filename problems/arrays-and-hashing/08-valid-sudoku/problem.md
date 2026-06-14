# 08. Valid Sudoku

- **LeetCode:** [#36](https://leetcode.com/problems/valid-sudoku/)
- **Difficulty:** Medium
- **Pattern:** Arrays & Hashing (set per row/col/box)
- **Target:** Time O(1) — board is fixed 9×9, so 81 cells. Space O(1).

## Problem

Determine if a 9×9 Sudoku board is **valid**. Only the filled cells need to be validated according to the rules:

1. Each row must contain digits `1-9` without repetition.
2. Each column must contain digits `1-9` without repetition.
3. Each of the nine 3×3 sub-boxes must contain digits `1-9` without repetition.

The board may be partially filled, where empty cells are filled with `'.'`. A valid board is **not** necessarily solvable.

## Constraints

- `board.length == 9`
- `board[i].length == 9`
- `board[i][j]` is a digit `'1'-'9'` or `'.'`.

## Examples

### Example 1 — valid
```
Input:
[["5","3",".",".","7",".",".",".","."]
,["6",".",".","1","9","5",".",".","."]
,[".","9","8",".",".",".",".","6","."]
,["8",".",".",".","6",".",".",".","3"]
,["4",".",".","8",".","3",".",".","1"]
,["7",".",".",".","2",".",".",".","6"]
,[".","6",".",".",".",".","2","8","."]
,[".",".",".","4","1","9",".",".","5"]
,[".",".",".",".","8",".",".","7","9"]]
Output: true
```

### Example 2 — invalid (duplicate "8" in top-left 3×3 box and first column)
```
Input: same as Example 1 but board[0][0] = "8"
Output: false
```

## Hints

<details><summary>Hint 1 — three independent constraints</summary>
A digit is invalid if it appears twice in any single row, column, or 3×3 box.
</details>

<details><summary>Hint 2 — box index</summary>
The 3×3 box for cell `(r, c)` is `(r // 3, c // 3)`. Track 9 row sets, 9 col sets, 9 box sets.
</details>
