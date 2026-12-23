# Erect the Fence II

**Difficulty:** Hard
**Topics:** Array, Math, Geometry, Minimum Enclosing Circle
**Tags:**

**LeetCode:** [Problem 1924](https://leetcode.com/problems/erect-the-fence-ii/description/)

## Problem Description

You are given a 2D integer array `trees` where <code>trees[i] = [x<sub>i</sub>, y<sub>i</sub>]</code> represents the location of the i<sup>th</sup> tree in the garden.

You are asked to fence the entire garden using the minimum length of rope possible. The garden is well-fenced only if **all the trees are enclosed** and the rope used **forms a perfect circle**. A tree is considered enclosed if it is inside or on the border of the circle.

More formally, you must form a circle using the rope with a center `(x, y)` and radius `r` where all trees lie inside or on the circle and `r` is **minimum**.

Return _the center and radius of the circle as a length 3 array_ `[x, y, r]`. Answers within 10<sup>-5</sup> of the actual answer will be accepted.

## Examples

### Example 1:

![Example 1](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1900-1999/1924.Erect%20the%20Fence%20II/images/trees1.png)

```
Input: trees = [[1,1],[2,2],[2,0],[2,4],[3,3],[4,2]]
Output: [2.00000,2.00000,2.00000]
Explanation: The fence will have center = (2, 2) and radius = 2
```

### Example 2:

![Example 2](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1900-1999/1924.Erect%20the%20Fence%20II/images/trees2.png)

```
Input: trees = [[1,2],[2,2],[4,2]]
Output: [2.50000,2.00000,1.50000]
Explanation: The fence will have center = (2.5, 2) and radius = 1.5
```

## Constraints

- `1 <= trees.length <= 3000`
- `trees[i].length == 2`
- <code>0 <= x<sub>i</sub>, y<sub>i</sub> <= 3000</code>
