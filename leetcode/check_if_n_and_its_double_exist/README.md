# Check If N and Its Double Exist

**Difficulty:** Easy
**Topics:** Array, Hash Table, Two Pointers, Binary Search, Sorting
**Tags:**

**LeetCode:** [Problem 1346](https://leetcode.com/problems/check-if-n-and-its-double-exist/description/)

## Problem Description

Given an array `arr` of integers, check if there exist two indices `i` and `j` such that:

- `i != j`
- `0 <= i, j < arr.length`
- `arr[i] == 2 * arr[j]`

## Examples

### Example 1:

```
Input: arr = [10,2,5,3]
Output: true
Explanation: For i = 0 and j = 2, arr[i] == 10 == 2 * 5 == 2 * arr[j]
```

### Example 2:

```
Input: arr = [3,1,7,11]
Output: false
Explanation: There is no i and j that satisfy the conditions.
```

## Constraints

- `2 <= arr.length <= 500`
- <code>-10<sup>3</sup> <= arr[i] <= 10<sup>3</sup></code>
