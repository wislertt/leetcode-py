# Count Number of Special Subsequences

**Difficulty:** Hard
**Topics:** Array, Dynamic Programming
**Tags:**

**LeetCode:** [Problem 1955](https://leetcode.com/problems/count-number-of-special-subsequences/description/)

## Problem Description

A sequence is **special** if it consists of a **positive** number of `0`s, followed by a **positive** number of `1`s, then a **positive** number of `2`s.

- For example, `[0,1,2]` and `[0,0,1,1,1,2]` are special.
- In contrast, `[2,1,0]`, `[1]`, and `[0,1,2,0]` are not special.

Given an array `nums` (consisting of **only** integers `0`, `1`, and `2`), return _the **number of different subsequences** that are special_. Since the answer may be very large, **return it modulo** <code>10<sup>9</sup> + 7</code>.

A **subsequence** of an array is a sequence that can be derived from the array by deleting some or no elements without changing the order of the remaining elements. Two subsequences are **different** if the **set of indices** chosen are different.

## Examples

### Example 1:

```
Input: nums = [0,1,2,2]
Output: 3
Explanation: The special subsequences use the indices (0,1,2), (0,1,3) and (0,1,2,3).
```

### Example 2:

```
Input: nums = [2,2,0,0]
Output: 0
Explanation: There are no special subsequences in [2,2,0,0].
```

### Example 3:

```
Input: nums = [0,1,2,0,1,2]
Output: 7
Explanation: The special subsequences use the indices (0,1,2), (0,1,5), (0,1,2,5), (0,1,4,5), (0,3,4,5), (0,4,5) and (3,4,5).
```

## Constraints

- `1 <= nums.length <= 10^5`
- `0 <= nums[i] <= 2`
