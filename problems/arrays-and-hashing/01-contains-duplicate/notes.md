# Notes — Contains Duplicate

## Approach taken — hash set

```python
def containsDuplicate(self, nums: list[int]) -> bool:
    seen = set()
    for i in nums:
        if i in seen:
            return True
        seen.add(i)
    return False
```

Walk the list once. For each element, check "have I seen this before?" via an O(1) set lookup. Add it to the set if not. Return as soon as the first repeat shows up.

## Why this works

Set membership (`x in s`) is O(1) average — much faster than scanning the list for each element (which would be O(n²) overall). Each element is checked at most once, and early-exits the moment any duplicate is found.

## Complexity

- Time:  **O(n)** — single pass, O(1) per element
- Space: **O(n)** — the set can grow to all unique values

## Alternative — sort then check adjacent pairs

```python
def containsDuplicate(self, nums: list[int]) -> bool:
    nums.sort()
    for i in range(1, len(nums)):
        if nums[i] == nums[i - 1]:
            return True
    return False
```

Sorting brings duplicates next to each other (`[1,2,3,1]` → `[1,1,2,3]`), then one pass of neighbor comparisons catches them.

- Time:  **O(n log n)** — dominated by the sort
- Space: **O(1)** extra (if mutating input with in-place `.sort()`)

## Hash set vs. sort — tradeoffs

| Aspect | Hash set | Sort + scan |
|---|---|---|
| Time | O(n) | O(n log n) |
| Extra space | O(n) | O(1) (in-place) or O(n) (copy) |
| Mutates input? | No | Yes |
| Early exit? | Yes — possibly without seeing the whole array | Only during the scan; sort must finish first |
| Best case | O(1) — first two elements equal | Still Ω(n log n) |

**Pick the hash set by default** — O(n) beats O(n log n), and the extra O(n) space is usually fine. **Pick the sort** when memory is constrained, when you're sorting anyway for another reason, or when the interviewer asks the "what if no extra space?" follow-up.

## One-liner (good to know, not what to write under pressure)

```python
return len(set(nums)) != len(nums)
```

Same Big-O as the hash set version but **always** processes the entire array (no early exit). Idiomatic Python; mention it as a clean variant after presenting the early-exit version.

## What an interviewer wants to hear

If asked "which is better?", say: **hash set — O(n) beats O(n log n), extra O(n) space is acceptable.** Then mention the sort version as the space-optimal alternative. Knowing the tradeoff > picking one.

## Pitfalls / gotchas

- `set` uses **`.add()`**, not `.append()`. `.append()` is a `list` method. Confusing the two under pressure is one of the most common Python slips — this is the bug I hit on the first run.
- Don't forget to add the element to the set after the check, or the loop will never detect anything.

## Related problems

- [#136 Single Number](https://leetcode.com/problems/single-number/) — XOR trick, same "scan for duplicates" family
- [#287 Find the Duplicate Number](https://leetcode.com/problems/find-the-duplicate-number/) — duplicate detection with O(1) space using Floyd's cycle detection
- [#219 Contains Duplicate II](https://leetcode.com/problems/contains-duplicate-ii/) — within-k-distance variant, sliding window + set
