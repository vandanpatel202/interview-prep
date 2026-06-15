# 07. Partition Labels

- **LeetCode:** [#763](https://leetcode.com/problems/partition-labels/)
- **Difficulty:** Medium
- **Pattern:** Greedy
- **Target:** Time O(n), Space O(1) — alphabet is fixed size

## Problem

You are given a string `s`. Partition the string into as many parts as possible so that each letter appears in at most one part. Return a list of integers representing the size of these parts.

## Constraints

- `1 <= s.length <= 500`
- `s` consists of lowercase English letters.

## Examples

### Example 1
```
Input:  s = "ababcbacadefegdehijhklij"
Output: [9,7,8]
Explanation: "ababcbaca", "defegde", "hijhklij".
```

### Example 2
```
Input:  s = "eccbbbbdec"
Output: [10]
```

### Example 3
```
Input:  s = "abc"
Output: [1,1,1]
```

## Hints

<details><summary>Hint 1 — last occurrence</summary>
Precompute the last index of each character. A partition must extend at least to the last index of every character it contains.
</details>

<details><summary>Hint 2 — sweep</summary>
Walk the string while tracking `end = max(end, last[s[i]])`. When `i == end`, close the partition.
</details>
