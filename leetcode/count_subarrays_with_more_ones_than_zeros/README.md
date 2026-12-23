# Count Subarrays With More Ones Than Zeros

**Difficulty:** Medium
**Topics:** Array, Hash Table, Binary Search, Divide and Conquer, Binary Indexed Tree, Segment Tree, Merge Sort, Ordered Set
**Tags:**

**LeetCode:** [Problem 2031](https://leetcode.com/problems/count-subarrays-with-more-ones-than-zeros/description/)

## Problem Description

You are given a binary array `nums` containing only the integers `0` and `1`. Return _the number of **subarrays** in nums that have **more**_ `1`'_s than_ `0`_'s. Since the answer may be very large, return it **modulo**_ `10^9 + 7`.

A **subarray** is a contiguous sequence of elements within an array.

## Examples

### Example 1:

```
Input: nums = [0,1,1,0,1]
Output: 9
Explanation:
The subarrays of size 1 that have more ones than zeros are: [1], [1], [1]
The subarrays of size 2 that have more ones than zeros are: [1,1]
The subarrays of size 3 that have more ones than zeros are: [0,1,1], [1,1,0], [1,0,1]
The subarrays of size 4 that have more ones than zeros are: [1,1,0,1]
The subarrays of size 5 that have more ones than zeros are: [0,1,1,0,1]
```

### Example 2:

```
Input: nums = [0]
Output: 0
Explanation: No subarrays have more ones than zeros.
```

### Example 3:

```
Input: nums = [1]
Output: 1
Explanation:
The subarrays of size 1 that have more ones than zeros are: [1]
```

## Constraints

- `1 <= nums.length <= 10^5`
- `0 <= nums[i] <= 1`
