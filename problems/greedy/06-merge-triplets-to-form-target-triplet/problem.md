# 06. Merge Triplets to Form Target Triplet

- **LeetCode:** [#1899](https://leetcode.com/problems/merge-triplets-to-form-target-triplet/)
- **Difficulty:** Medium
- **Pattern:** Greedy
- **Target:** Time O(n), Space O(1)

## Problem

A triplet is an array of three integers. You are given a 2D array `triplets`, where `triplets[i] = [a_i, b_i, c_i]` describes the `i`th triplet. You are also given an integer array `target = [x, y, z]` that describes the triplet you want to obtain. You may perform the following operation any number of times: pick two indices `i, j`, replace `triplets[j]` with the pairwise max. Return `true` if it is possible to obtain `target` as an element of `triplets`, otherwise `false`.

## Constraints

- `1 <= triplets.length <= 10^5`
- `triplets[i].length == target.length == 3`
- `1 <= a_i, b_i, c_i, x, y, z <= 1000`

## Examples

### Example 1
```
Input:  triplets = [[2,5,3],[1,8,4],[1,7,5]], target = [2,7,5]
Output: true
```

### Example 2
```
Input:  triplets = [[3,4,5],[4,5,6]], target = [3,2,5]
Output: false
```

### Example 3
```
Input:  triplets = [[2,5,3],[2,3,4],[1,2,5],[5,2,3]], target = [5,5,5]
Output: true
```

## Hints

<details><summary>Hint 1 — skip oversized</summary>
Any triplet with a component greater than the corresponding target component can never contribute (the max would push past the target).
</details>

<details><summary>Hint 2 — check coverage</summary>
Among the remaining "valid" triplets, you just need to see if some triplet hits target[0], some hits target[1], and some hits target[2].
</details>
