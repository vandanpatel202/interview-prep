# 04. Group Anagrams

- **LeetCode:** [#49](https://leetcode.com/problems/group-anagrams/)
- **Difficulty:** Medium
- **Pattern:** Arrays & Hashing
- **Target:** Time O(n · k) where k = max string length, Space O(n · k)

## Problem

Given an array of strings `strs`, group the anagrams together. You can return the groups in any order, and the strings within each group in any order.

## Constraints

- `1 <= strs.length <= 10^4`
- `0 <= strs[i].length <= 100`
- `strs[i]` consists of lowercase English letters.

## Examples

### Example 1
```
Input:  strs = ["eat","tea","tan","ate","nat","bat"]
Output: [["bat"],["nat","tan"],["ate","eat","tea"]]
```

### Example 2
```
Input:  strs = [""]
Output: [[""]]
```

### Example 3
```
Input:  strs = ["a"]
Output: [["a"]]
```

## Hints

<details><summary>Hint 1 — approach</summary>
You need a canonical "fingerprint" that two anagrams share. Group by that key.
</details>

<details><summary>Hint 2 — fingerprint choices</summary>
Sorted-string key is O(k log k) per word but trivial to write. Count-of-26-letters key (as a tuple) is O(k) per word but slightly more code.
</details>
