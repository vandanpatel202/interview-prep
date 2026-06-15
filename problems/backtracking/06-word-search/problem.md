# 06. Word Search

- **LeetCode:** [#79](https://leetcode.com/problems/word-search/)
- **Difficulty:** Medium
- **Pattern:** Backtracking
- **Target:** Time O(m * n * 4^L) where L = len(word); Space O(L)

## Problem

Given an `m x n` grid of characters `board` and a string `word`, return `true` if `word` exists in the grid. The word can be constructed from letters of sequentially adjacent cells, where adjacent cells are horizontally or vertically neighboring. The same letter cell may **not** be used more than once.

## Constraints

- `m == board.length`
- `n == board[i].length`
- `1 <= m, n <= 6`
- `1 <= word.length <= 15`
- `board` and `word` consist of only lowercase and uppercase English letters.

## Examples

### Example 1
```
Input:  board = [["A","B","C","E"],
                 ["S","F","C","S"],
                 ["A","D","E","E"]], word = "ABCCED"
Output: true
```

### Example 2
```
Input:  board = [["A","B","C","E"],
                 ["S","F","C","S"],
                 ["A","D","E","E"]], word = "SEE"
Output: true
```

### Example 3
```
Input:  board = [["A","B","C","E"],
                 ["S","F","C","S"],
                 ["A","D","E","E"]], word = "ABCB"
Output: false
```

## Hints

<details><summary>Hint 1 — approach</summary>
Try DFS from each cell. At each step, match `word[k]`; recurse into the 4 neighbors for `word[k+1]`. Mark the cell visited before recursing and unmark after — classic backtracking.
</details>

<details><summary>Hint 2 — in-place visited</summary>
You can avoid a separate visited set by temporarily mutating `board[r][c]` to a sentinel (e.g. `'#'`) before recursing, then restoring it after. Saves O(L) memory and a hash lookup per step.
</details>
