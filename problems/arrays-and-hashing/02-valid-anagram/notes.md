# Notes — Valid Anagram

## Approach taken — two parallel hashmaps

```python
from collections import Counter   # imported but not used in this version

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        count_s, count_t = {}, {}
        for i in range(len(s)):
            count_s[s[i]] = count_s.get(s[i], 0) + 1
            count_t[t[i]] = count_t.get(t[i], 0) + 1

        return count_s == count_t
```

Build a `char → count` map for each string, then compare the maps. Two strings are anagrams iff their character counts match exactly.

## Why this works

An anagram is, by definition, a rearrangement of the same multiset of characters. Two multisets are equal iff their frequency maps are equal. Dict equality in Python compares keys + values regardless of insertion order, which is exactly what we want.

The length check up front is a free early exit — strings of different lengths can't possibly be anagrams.

## Complexity

- Time:  **O(n)** — one pass over each string, O(1) per char to update the dict
- Space: **O(k)** where `k` is the alphabet size (≤ 26 for this problem, so effectively O(1))

## Alternatives

### One-liner with `Counter`

```python
from collections import Counter

def isAnagram(self, s: str, t: str) -> bool:
    return Counter(s) == Counter(t)
```

Mechanically the same as the explicit loop — `Counter` is a `dict` subclass that builds the frequency map for you. Same O(n) time, same O(k) space. Idiomatic and short, but in an interview you should mention the explicit-loop version too so you don't look like you're hiding behind a library.

### Sorted strings

```python
def isAnagram(self, s: str, t: str) -> bool:
    return sorted(s) == sorted(t)
```

Anagrams sort to identical strings. Trivially correct, but **O(n log n)** time — strictly worse asymptotically than the hashmap. Acceptable for tiny inputs; worth mentioning as a "back-pocket alternative if I forgot the hashmap pattern."

### Single hashmap (increment + decrement)

```python
def isAnagram(self, s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    counts = {}
    for cs, ct in zip(s, t):
        counts[cs] = counts.get(cs, 0) + 1
        counts[ct] = counts.get(ct, 0) - 1
    return all(v == 0 for v in counts.values())
```

Saves the second dict. Increment for `s`, decrement for `t`. If everything cancels to zero at the end → anagram. Same Big-O as the two-dict version, just uses ~half the space constant.

### Fixed 26-int array (most space-efficient)

```python
def isAnagram(self, s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    counts = [0] * 26
    for cs, ct in zip(s, t):
        counts[ord(cs) - ord('a')] += 1
        counts[ord(ct) - ord('a')] -= 1
    return all(c == 0 for c in counts)
```

The interviewer-favorite when the problem guarantees lowercase English letters. Fixed-size array → genuinely O(1) extra space (no dict overhead at all). Slightly less general — breaks the moment the alphabet expands beyond a-z.

## Tradeoffs at a glance

| Approach | Time | Space | Notes |
|---|---|---|---|
| Two hashmaps (yours) | O(n) | O(k) | Most explicit; good for showing the logic |
| `Counter(s) == Counter(t)` | O(n) | O(k) | One-liner; mention it but write the loop too |
| Single map, ±1 | O(n) | O(k) | Half the constant; tiny readability cost |
| 26-int array | O(n) | O(1) | Optimal when alphabet is bounded |
| `sorted(s) == sorted(t)` | O(n log n) | O(n) | Trivial to write; worse Big-O |

## Pitfalls / gotchas

- **`d[k].get(...)` is not the same as `d.get(k, ...)`.** Bit me on the first attempt: I wrote `count_s[s].get(s[i], 0)` (lookup the whole string `s` as a key) when I meant `count_s.get(s[i], 0)`. The fix is on the **outer dict**, not chained off an already-indexed value.
- **`d[k] = d.get(k, 0)` doesn't increment.** Missed the `+ 1` initially → all counts ended up as 0. Easy mistake when typing quickly; sanity-check by printing one entry mid-loop.
- **Forgetting the length early-exit.** Without it, you do unnecessary work *and* `count_s == count_t` would still return False, but it's a stylistic miss not to bail out as soon as you can.
- **`defaultdict(int)` is cleaner than `.get(c, 0) + 1`.** `from collections import defaultdict; counts = defaultdict(int); counts[c] += 1`. Worth knowing.
- **Unicode follow-up.** The problem's follow-up asks: "what if the inputs contain Unicode?" The hashmap and `Counter` versions just work. The 26-int-array version doesn't.

## What an interviewer wants to hear

> "I'll use a hashmap — count characters in each string, then compare. That's O(n) time and O(k) space where k is the alphabet size. If the problem constrains the alphabet to lowercase English letters, I can swap the dicts for two fixed 26-int arrays, which is genuinely O(1) extra space. Sorting and comparing also works in one line but it's O(n log n), so I'd only mention it as a fallback."

Three approaches, two complexities, one chosen — that's the discussion the interviewer is grading on.

## Related problems

- [#49 Group Anagrams](https://leetcode.com/problems/group-anagrams/) — same canonical-key idea, grouping equivalent strings
- [#383 Ransom Note](https://leetcode.com/problems/ransom-note/) — "can s be built from t's characters?" — same frequency-counting pattern, asymmetric
- [#438 Find All Anagrams in a String](https://leetcode.com/problems/find-all-anagrams-in-a-string/) — anagram + sliding window
- [#567 Permutation in String](https://leetcode.com/problems/permutation-in-string/) — close cousin of #438
