# Maximum Area of a Piece of Cake After Horizontal and Vertical Cuts

**Difficulty:** Medium
**Topics:** Array, Greedy, Sorting
**Tags:**

**LeetCode:** [Problem 1465](https://leetcode.com/problems/maximum-area-of-a-piece-of-cake-after-horizontal-and-vertical-cuts/description/)

## Problem Description

You are given a rectangular cake of size `h x w` and two arrays of integers `horizontalCuts` and `verticalCuts` where:

- `horizontalCuts[i]` is the distance from the top of the rectangular cake to the i<sup>th</sup> horizontal cut and similarly, and
- `verticalCuts[j]` is the distance from the left of the rectangular cake to the j<sup>th</sup> vertical cut.

Return _the maximum area of a piece of cake after you cut at each horizontal and vertical position provided in the arrays_ `horizontalCuts` _and_ `verticalCuts`. Since the answer can be a large number, return this **modulo** 10<sup>9</sup> + 7.

## Examples

### Example 1:

![Example 1](https://assets.leetcode.com/uploads/2020/05/14/leetcode_max_area_2.png)

```
Input: h = 5, w = 4, horizontalCuts = [1,2,4], verticalCuts = [1,3]
Output: 4
Explanation: The figure above represents the given rectangular cake. Red lines are the horizontal and vertical cuts. After you cut the cake, the green piece of cake has the maximum area.
```

### Example 2:

![Example 2](https://assets.leetcode.com/uploads/2020/05/14/leetcode_max_area_3.png)

```
Input: h = 5, w = 4, horizontalCuts = [3,1], verticalCuts = [1]
Output: 6
Explanation: The figure above represents the given rectangular cake. Red lines are the horizontal and vertical cuts. After you cut the cake, the green and yellow pieces of cake have the maximum area.
```

### Example 3:

```
Input: h = 5, w = 4, horizontalCuts = [3], verticalCuts = [3]
Output: 9
```

## Constraints

- <code>2 <= h, w <= 10<sup>9</sup></code>
- <code>1 <= horizontalCuts.length <= min(h - 1, 10<sup>5</sup>)</code>
- <code>1 <= verticalCuts.length <= min(w - 1, 10<sup>5</sup>)</code>
- `1 <= horizontalCuts[i] < h`
- `1 <= verticalCuts[i] < w`
- All the elements in `horizontalCuts` are distinct.
- All the elements in `verticalCuts` are distinct.
