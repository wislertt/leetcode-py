# Circle and Rectangle Overlapping

**Difficulty:** Medium
**Topics:** Math, Geometry
**Tags:**

**LeetCode:** [Problem 1401](https://leetcode.com/problems/circle-and-rectangle-overlapping/description/)

## Problem Description

You are given a circle represented by its radius `radius` and center coordinates `(xCenter, yCenter)`. You are also given an axis-aligned rectangle represented by `(x1, y1, x2, y2)`, where `(x1, y1)` is the bottom-left corner and `(x2, y2)` is the top-right corner of the rectangle.

Return `true` if the circle and rectangle overlap; otherwise, return `false`.

Two shapes overlap if they share at least one point. Points on the boundaries are included, so touching at a single point also counts as overlapping.

## Examples

### Example 1:

![Example 1](https://assets.leetcode.com/uploads/2020/02/20/sample_4_1728.png)

```
Input: radius = 1, xCenter = 0, yCenter = 0, x1 = 1, y1 = -1, x2 = 3, y2 = 1
Output: true
Explanation: The circle is centered at (0, 0) with radius 1, and the rectangle extends from (1, -1) to (3, 1).
The circle and rectangle touch at the point (1, 0), which lies on the circle's boundary and the rectangle's left edge.
Since they share at least one point, they overlap. Therefore, return true.
```

### Example 2:

```
Input: radius = 1, xCenter = 1, yCenter = 1, x1 = 1, y1 = -3, x2 = 2, y2 = -1
Output: false
Explanation: The circle is centered at (1, 1) with radius 1, while the rectangle extends from (1, -3) to (2, -1).
The closest point on the rectangle to the circle's center is (1, -1). The distance between these points is 2, which is greater than the circle's radius of 1.
Since the circle cannot reach the rectangle, they do not overlap. Therefore, return false.
```

### Example 3:

![Example 3](https://assets.leetcode.com/uploads/2020/02/20/sample_2_1728.png)

```
Input: radius = 1, xCenter = 0, yCenter = 0, x1 = -1, y1 = 0, x2 = 0, y2 = 1
Output: true
Explanation: The circle is centered at (0, 0) with radius 1, and the rectangle extends from (-1, 0) to (0, 1).
The point (0, 0) is both the center of the circle and the bottom-right corner of the rectangle.
Since this point belongs to both shapes, they overlap. Therefore, return true.
```

## Constraints

- `1 <= radius <= 2000`
- <code>-10<sup>4</sup> <= xCenter, yCenter <= 10<sup>4</sup></code>
- <code>-10<sup>4</sup> <= x1 < x2 <= 10<sup>4</sup></code>
- <code>-10<sup>4</sup> <= y1 < y2 <= 10<sup>4</sup></code>
