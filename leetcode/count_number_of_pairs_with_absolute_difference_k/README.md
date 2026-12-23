# Count Number of Pairs With Absolute Difference K

**Difficulty:** Easy
**Topics:** Array, Hash Table, Counting
**Tags:**

**LeetCode:** [Problem 2006](https://leetcode.com/problems/count-number-of-pairs-with-absolute-difference-k/description/)

## Problem Description

Given an integer array `nums` and an integer `k`, return _the number of pairs_ `(i, j)` _where_ `i < j` _such that_ `|nums[i] - nums[j]| == k`.

The value of `|x|` is defined as:

- `x` if `x >= 0`.
- `-x` if `x < 0`.

## Examples

### Example 1:

```
Input: nums = [1,2,2,1], k = 1
Output: 4
Explanation: The pairs with an absolute difference of 1 are at indices:
- (0, 1): values 1 and 2
- (0, 2): values 1 and 2
- (1, 3): values 2 and 1
- (2, 3): values 2 and 1
```

### Example 2:

```
Input: nums = [1,3], k = 3
Output: 0
Explanation: There are no pairs with an absolute difference of 3.
```

### Example 3:

```
Input: nums = [3,2,1,5,4], k = 2
Output: 3
Explanation: The pairs with an absolute difference of 2 are at indices:
- (0, 2): values 3 and 1
- (0, 3): values 3 and 5
- (1, 4): values 2 and 4
```

## Constraints

- `1 <= nums.length <= 200`
- `1 <= nums[i] <= 100`
- `1 <= k <= 99`
