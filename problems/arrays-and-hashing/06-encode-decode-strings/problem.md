# 06. Encode and Decode Strings

- **LeetCode:** [#271](https://leetcode.com/problems/encode-and-decode-strings/) (premium) — also on [LintCode #659](https://www.lintcode.com/problem/659/) and [NeetCode](https://neetcode.io/problems/string-encode-and-decode)
- **Difficulty:** Medium
- **Pattern:** Arrays & Hashing (string design)
- **Target:** Time O(n) encode and decode, Space O(n)

## Problem

Design an algorithm to encode a list of strings into a single string, and another to decode that single string back into the original list. The encoded format must round-trip exactly, even when strings contain unusual characters.

Implement a `Codec` class with two methods:
- `encode(strs: List[str]) -> str`
- `decode(s: str) -> List[str]`

## Constraints

- `0 <= len(strs) <= 200`
- `0 <= len(strs[i]) <= 200`
- Strings may contain **any** Unicode characters (including digits, separators you might pick, etc.).

## Examples

### Example 1
```
Input:  strs = ["lint","code","love","you"]
Output: ["lint","code","love","you"]   # after encode → decode
```

### Example 2
```
Input:  strs = ["we","say",":","yes"]
Output: ["we","say",":","yes"]
```

## Hints

<details><summary>Hint 1 — why a naked delimiter fails</summary>
If you pick `","` as a separator, an input that already contains `","` becomes ambiguous on decode.
</details>

<details><summary>Hint 2 — length-prefix encoding</summary>
Prefix each string with its length and a non-digit marker, e.g. `"4#lint4#code"`. On decode, read the integer up to the marker, then take exactly that many chars.
</details>
