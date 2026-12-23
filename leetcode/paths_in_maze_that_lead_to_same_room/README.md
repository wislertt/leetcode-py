# Paths in Maze That Lead to Same Room

**Difficulty:** Medium
**Topics:** Graph Theory
**Tags:**

**LeetCode:** [Problem 2077](https://leetcode.com/problems/paths-in-maze-that-lead-to-same-room/description/)

## Problem Description

A maze consists of `n` rooms numbered from `1` to `n`, and some rooms are connected by corridors. You are given a 2D integer array `corridors` where <code>corridors[i] = [room1<sub>i</sub>, room2<sub>i</sub>]</code> indicates that there is a corridor connecting <code>room1<sub>i</sub></code> and <code>room2<sub>i</sub></code>, allowing a person in the maze to go from <code>room1<sub>i</sub></code> to <code>room2<sub>i</sub></code> **and vice versa**.

The designer of the maze wants to know how confusing the maze is. The **confusion score** of the maze is the number of different cycles of **length 3**.

- For example, `1 → 2 → 3 → 1` is a cycle of length 3, but `1 → 2 → 3 → 4` and `1 → 2 → 3 → 2 → 1` are not.

Two cycles are considered to be **different** if one or more of the rooms visited in the first cycle is **not** in the second cycle.

Return _the **confusion score** of the maze._

## Examples

### Example 1:

![Example 1](https://assets.leetcode.com/uploads/2021/11/14/image-20211114164827-1.png)

```
Input: n = 5, corridors = [[1,2],[5,2],[4,1],[2,4],[3,1],[3,4]]
Output: 2
Explanation:
One cycle of length 3 is 4 → 1 → 3 → 4, denoted in red.
Note that this is the same cycle as 3 → 4 → 1 → 3 or 1 → 3 → 4 → 1 because the rooms are the same.
Another cycle of length 3 is 1 → 2 → 4 → 1, denoted in blue.
Thus, there are two different cycles of length 3.
```

### Example 2:

![Example 2](https://assets.leetcode.com/uploads/2021/11/14/image-20211114164851-2.png)

```
Input: n = 4, corridors = [[1,2],[3,4]]
Output: 0
Explanation:
There are no cycles of length 3.
```

## Constraints

- `2 <= n <= 1000`
- <code>1 <= corridors.length <= 5 * 10<sup>4</sup></code>
- `corridors[i].length == 2`
- <code>1 <= room1<sub>i</sub>, room2<sub>i</sub> <= n</code>
- <code>room1<sub>i</sub> != room2<sub>i</sub></code>
- There are no duplicate corridors.
