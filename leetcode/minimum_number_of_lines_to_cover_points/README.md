# Minimum Number of Lines to Cover Points

**Difficulty:** Medium
**Topics:** Array, Hash Table, Math, Dynamic Programming, Backtracking, Bit Manipulation, Geometry, Bitmask
**Tags:**

**LeetCode:** [Problem 2152](https://leetcode.com/problems/minimum-number-of-lines-to-cover-points/description/)

## Problem Description

You are given an array `points` where <code>points[i] = [x<sub>i</sub>, y<sub>i</sub>]</code> represents a point on an **X-Y** plane.

**Straight lines** are going to be added to the **X-Y** plane, such that every point is covered by at **least** one line.

Return _the **minimum** number of **straight lines** needed to cover all the points_.

## Examples

### Example 1:

![Example 1](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/2100-2199/2152.Minimum%20Number%20of%20Lines%20to%20Cover%20Points/images/image-20220123200023-1.png)

```
Input: points = [[0,1],[2,3],[4,5],[4,3]]
Output: 2
Explanation: The minimum number of straight lines needed is two. One possible solution is to add:
- One line connecting the point at (0, 1) to the point at (4, 5).
- Another line connecting the point at (2, 3) to the point at (4, 3).
```

### Example 2:

![Example 2](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/2100-2199/2152.Minimum%20Number%20of%20Lines%20to%20Cover%20Points/images/image-20220123200057-3.png)

```
Input: points = [[0,2],[-2,-2],[1,4]]
Output: 1
Explanation: The minimum number of straight lines needed is one. The only solution is to add:
- One line connecting the point at (-2, -2) to the point at (1, 4).
```

## Constraints

- `1 <= points.length <= 10`
- `points[i].length == 2`
- <code>-100 <= x<sub>i</sub>, y<sub>i</sub> <= 100</code>
- All the `points` are **unique**.
