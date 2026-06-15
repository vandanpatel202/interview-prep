# 03. Word Search II

- **LeetCode:** [#212](https://leetcode.com/problems/word-search-ii/)
- **Difficulty:** Hard
- **Pattern:** Tries
- **Target:** Time O(M * N * 4 * 3^(L-1)) over the board with trie pruning, Space O(total chars in words)

## Problem

Given an `m x n` board of characters and a list of strings `words`, return all words on the board.

Each word must be constructed from letters of sequentially adjacent cells, where adjacent cells are horizontally or vertically neighboring. The same letter cell may not be used more than once in a word.

## Constraints

- `m == board.length`
- `n == board[i].length`
- `1 <= m, n <= 12`
- `board[i][j]` is a lowercase English letter.
- `1 <= words.length <= 3 * 10^4`
- `1 <= words[i].length <= 10`
- `words[i]` consists of lowercase English letters.
- All strings of `words` are unique.

## Examples

### Example 1
```
Input:
board = [["o","a","a","n"],
         ["e","t","a","e"],
         ["i","h","k","r"],
         ["i","f","l","v"]]
words = ["oath","pea","eat","rain"]
Output: ["eat","oath"]
```

### Example 2
```
Input:
board = [["a","b"],
         ["c","d"]]
words = ["abcb"]
Output: []
```

## Hints

<details><summary>Hint 1 — share work across words</summary>
Insert all `words` into a trie so a single DFS over the board can explore all candidate words simultaneously, pruning the moment no child exists.
</details>

<details><summary>Hint 2 — avoid duplicates and over-search</summary>
When a trie node marks the end of a word, record it and unset the marker so the same word isn't added twice; you can also prune dead trie branches to speed up subsequent searches.
</details>
