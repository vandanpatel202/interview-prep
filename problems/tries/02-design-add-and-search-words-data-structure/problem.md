# 02. Design Add and Search Words Data Structure

- **LeetCode:** [#211](https://leetcode.com/problems/design-add-and-search-words-data-structure/)
- **Difficulty:** Medium
- **Pattern:** Tries
- **Target:** `addWord` O(L); `search` O(L) without wildcards, up to O(26^L) worst case with all dots

## Problem

Design a data structure that supports adding new words and finding if a string matches any previously added string.

Implement the `WordDictionary` class:

- `WordDictionary()` — initializes the object.
- `void addWord(word)` — adds `word` to the data structure; it can be matched later.
- `bool search(word)` — returns `true` if there is any string in the data structure that matches `word`, or `false` otherwise. `word` may contain dots `.` where dots can match any letter.

## Constraints

- `1 <= word.length <= 25`
- `word` in `addWord` consists of lowercase English letters.
- `word` in `search` consists of `.` or lowercase English letters.
- There will be at most `2` dots in `word` for `search` queries (per LC original); solutions should still tolerate more.
- At most `10^4` calls will be made to `addWord` and `search`.

## Examples

### Example 1
```
Input:
["WordDictionary","addWord","addWord","addWord","search","search","search","search"]
[[],["bad"],["dad"],["mad"],["pad"],["bad"],[".ad"],["b.."]]
Output: [null,null,null,null,false,true,true,true]
```

### Example 2
```
Input:
["WordDictionary","addWord","search","search"]
[[],["a"],["a"],["."]]
Output: [null,null,true,true]
```

## Hints

<details><summary>Hint 1 — storage</summary>
A trie keyed by character with an `is_end` flag is a natural fit for `addWord`.
</details>

<details><summary>Hint 2 — wildcard search</summary>
When `search` hits a `.`, recurse (or DFS) into every existing child of the current node; otherwise follow the single matching child.
</details>
