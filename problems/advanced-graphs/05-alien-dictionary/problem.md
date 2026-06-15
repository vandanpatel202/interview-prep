# 05. Alien Dictionary

- **LeetCode:** [#269](https://leetcode.com/problems/alien-dictionary/)
- **Difficulty:** Hard
- **Pattern:** Advanced Graphs
- **Target:** Time O(C), Space O(1) — where C is the total content of all words

## Problem

There is a new alien language that uses the English alphabet. However, the order among the letters is unknown to you.

You are given a list of strings `words` from the alien language's dictionary, where the strings in `words` are sorted **lexicographically** by the rules of this new language.

Return *a string of the unique letters in the new alien language sorted in lexicographically increasing order by the new language's rules.* If there is no solution, return `""`. If there are multiple solutions, return **any of them**.

## Constraints

- `1 <= words.length <= 100`
- `1 <= words[i].length <= 100`
- `words[i]` consists of only lowercase English letters.

## Examples

### Example 1
```
Input:  words = ["wrt","wrf","er","ett","rftt"]
Output: "wertf"
```

### Example 2
```
Input:  words = ["z","x"]
Output: "zx"
```

### Example 3
```
Input:  words = ["z","x","z"]
Output: ""
Explanation: The order is invalid, so return "".
```

## Hints

<details><summary>Hint 1 — derive edges</summary>
For each adjacent pair of words, the first differing character gives an ordering constraint a < b. Watch the prefix invalid case: if `words[i]` is a prefix of `words[i+1]`'s shorter completion (e.g. ["abc","ab"]), return "".
</details>

<details><summary>Hint 2 — topological sort</summary>
Build a directed graph from those constraints and topologically sort it (Kahn's BFS or DFS). If a cycle exists, return "". Collect all distinct letters so isolated ones still appear.
</details>
