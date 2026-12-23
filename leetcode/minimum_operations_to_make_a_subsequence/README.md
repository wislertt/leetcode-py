# Minimum Operations to Make a Subsequence

**Difficulty:** Hard
**Topics:** Array, Hash Table, Binary Search, Greedy, Longest Increasing Subsequence
**Tags:**

**LeetCode:** [Problem 1713](https://leetcode.com/problems/minimum-operations-to-make-a-subsequence/description/)

## Problem Description

You are given an array `target` that consists of **distinct** integers and another integer array `arr` that **can** have duplicates.

In one operation, you can insert any integer at any position in `arr`. For example, if `arr = [1,4,1,2]`, you can add `3` in the middle and make it <code>[1,4,<u>3</u>,1,2]</code>. Note that you can insert the integer at the very beginning or end of the array.

Return _the **minimum** number of operations needed to make_ `target` _a **subsequence** of_ `arr`_._

A **subsequence** of an array is a new array generated from the original array by deleting some elements (possibly none) without changing the remaining elements' relative order. For example, `[2,7,4]` is a subsequence of <code>[4,<u>2</u>,3,<u>7</u>,2,1,<u>4</u>]</code> (the underlined elements), while `[2,4,2]` is not.

## Examples

### Example 1:

```
Input: target = [5,1,3], arr = [9,4,2,3,4]
Output: 2
Explanation: You can add 5 and 1 in such a way that makes arr = [5,9,4,1,2,3,4], then target will be a subsequence of arr.
```

### Example 2:

```
Input: target = [6,4,8,1,3,2], arr = [4,7,6,2,3,8,6,1]
Output: 3
```

## Constraints

- <code>1 <= target.length, arr.length <= 10<sup>5</sup></code>
- <code>1 <= target[i], arr[i] <= 10<sup>9</sup></code>
- `target` contains no duplicates.
