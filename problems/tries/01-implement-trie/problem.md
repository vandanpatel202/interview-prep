# 01. Implement Trie (Prefix Tree)

- **LeetCode:** [#208](https://leetcode.com/problems/implement-trie-prefix-tree/)
- **Difficulty:** Medium
- **Pattern:** Tries
- **Target:** Time O(L) per op (L = word length), Space O(total chars)

## Problem

A **trie** (pronounced "try") is a tree data structure used to efficiently store and retrieve keys in a dataset of strings. There are many applications, such as autocomplete and spellchecker.

Implement the `Trie` class:

- `Trie()` — initializes the trie object.
- `void insert(String word)` — inserts the string `word` into the trie.
- `boolean search(String word)` — returns `true` if the string `word` is in the trie (i.e. was inserted before), and `false` otherwise.
- `boolean startsWith(String prefix)` — returns `true` if there is a previously inserted string `word` that has the prefix `prefix`, and `false` otherwise.

## Constraints

- `1 <= word.length, prefix.length <= 2000`
- `word` and `prefix` consist only of lowercase English letters.
- At most `3 * 10^4` calls in total will be made to `insert`, `search`, and `startsWith`.

## Examples

### Example 1
```
Input:
["Trie", "insert", "search", "search", "startsWith", "insert", "search"]
[[], ["apple"], ["apple"], ["app"], ["app"], ["app"], ["app"]]
Output: [null, null, true, false, true, null, true]
```

### Example 2
```
Input:
["Trie", "insert", "search"]
[[], ["a"], ["a"]]
Output: [null, null, true]
```

## Hints

<details><summary>Hint 1 — node shape</summary>
Each node holds a map (or 26-array) of child characters plus an `is_end` flag marking complete words.
</details>

<details><summary>Hint 2 — operations</summary>
`insert`, `search`, and `startsWith` all walk character-by-character from the root; `search` also checks the `is_end` flag at the final node.
</details>
