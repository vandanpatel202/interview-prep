# 03. Koko Eating Bananas

- **LeetCode:** [#875](https://leetcode.com/problems/koko-eating-bananas/)
- **Difficulty:** Medium
- **Pattern:** Binary Search
- **Target:** Time O(n log m), Space O(1) — where m = max(piles)

## Problem

Koko loves to eat bananas. There are `n` piles of bananas, the `i`th pile has `piles[i]` bananas. The guards have gone and will come back in `h` hours.

Koko can decide her bananas-per-hour eating speed of `k`. Each hour, she chooses some pile of bananas and eats `k` bananas from that pile. If the pile has less than `k` bananas, she eats all of them instead and will not eat any more bananas during this hour.

Koko likes to eat slowly but still wants to finish eating all the bananas before the guards return. Return the **minimum integer** `k` such that she can eat all the bananas within `h` hours.

## Constraints

- `1 <= piles.length <= 10^4`
- `piles.length <= h <= 10^9`
- `1 <= piles[i] <= 10^9`

## Examples

### Example 1
```
Input:  piles = [3,6,7,11], h = 8
Output: 4
```

### Example 2
```
Input:  piles = [30,11,23,4,20], h = 5
Output: 30
```

### Example 3
```
Input:  piles = [30,11,23,4,20], h = 6
Output: 23
```

## Hints

<details><summary>Hint 1 — search the answer</summary>
The answer `k` lies in `[1, max(piles)]`. For any candidate `k`, hours needed is `sum(ceil(p / k) for p in piles)`. The feasibility function is monotonic in `k`, so binary search.
</details>

<details><summary>Hint 2 — ceil without floats</summary>
`ceil(p / k)` can be computed as `(p + k - 1) // k` to avoid floating-point pitfalls.
</details>
