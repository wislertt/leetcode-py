# Remove All Ones With Row and Column Flips II

**Difficulty:** Medium
**Topics:** Array, Bit Manipulation, Breadth-First Search, Matrix
**Tags:**

**LeetCode:** [Problem 2174](https://leetcode.com/problems/remove-all-ones-with-row-and-column-flips-ii/description/)

## Problem Description

You are given a **0-indexed** `m x n` **binary** matrix `grid`.

In one operation, you can choose any `i` and `j` that meet the following conditions:

- `0 <= i < m`
- `0 <= j < n`
- `grid[i][j] == 1`

and change the values of **all** cells in row `i` and column `j` to zero.

Return _the **minimum** number of operations needed to remove all_ `1`_'s from_ `grid`.

## Examples

### Example 1:

![Example 1](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/2100-2199/2174.Remove%20All%20Ones%20With%20Row%20and%20Column%20Flips%20II/images/image-20220213162716-1.png)

```
Input: grid = [[1,1,1],[1,1,1],[0,1,0]]
Output: 2
Explanation: In the first operation, change all cell values of row 1 and column 1 to zero.
In the second operation, change all cell values of row 0 and column 0 to zero.
```

### Example 2:

![Example 2](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/2100-2199/2174.Remove%20All%20Ones%20With%20Row%20and%20Column%20Flips%20II/images/image-20220213162737-2.png)

```
Input: grid = [[0,1,0],[1,0,1],[0,1,0]]
Output: 2
Explanation: In the first operation, change all cell values of row 1 and column 0 to zero.
In the second operation, change all cell values of row 2 and column 1 to zero.
Note that we cannot perform an operation using row 1 and column 1 because grid[1][1] != 1.
```

### Example 3:

![Example 3](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/2100-2199/2174.Remove%20All%20Ones%20With%20Row%20and%20Column%20Flips%20II/images/image-20220213162752-3.png)

```
Input: grid = [[0,0],[0,0]]
Output: 0
Explanation: There are no 1's to remove so return 0.
```

## Constraints

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 15`
- `1 <= m * n <= 15`
- `grid[i][j]` is either `0` or `1`.
