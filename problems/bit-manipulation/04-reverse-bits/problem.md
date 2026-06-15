# 04. Reverse Bits

- **LeetCode:** [#190](https://leetcode.com/problems/reverse-bits/)
- **Difficulty:** Easy
- **Pattern:** Bit Manipulation
- **Target:** Time O(1) (32 iterations), Space O(1)

## Problem

Reverse the bits of a given 32-bit unsigned integer.

Note: In some languages there is no unsigned integer type; the input/output will be given as a signed integer with the same internal binary representation. The implementation should not differ.

## Constraints

- The input must be a binary string of length 32.

## Examples

### Example 1
```
Input:  n = 0b00000010100101000001111010011100  (43261596)
Output:     0b00111001011110000010100101000000  (964176192)
```

### Example 2
```
Input:  n = 0b11111111111111111111111111111101  (4294967293)
Output:     0b10111111111111111111111111111111  (3221225471)
```

### Example 3
```
Input:  n = 0
Output: 0
```

## Hints

<details><summary>Hint 1 — bit-by-bit</summary>
Loop 32 times: pull the lowest bit of `n` with `n & 1`, shift result left by one and OR in that bit, then right-shift `n`.
</details>

<details><summary>Hint 2 — divide and conquer</summary>
Swap halves, then quarters, then bytes, etc. with masks like `0xFFFF0000`, `0xFF00FF00`, `0xF0F0F0F0`, `0xCCCCCCCC`, `0xAAAAAAAA`.
</details>
