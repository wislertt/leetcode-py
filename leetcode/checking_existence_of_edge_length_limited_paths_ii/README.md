# Checking Existence of Edge Length Limited Paths II

**Difficulty:** Hard
**Topics:** Depth-First Search, Union-Find, Graph Theory, Design, Sorting, Heap (Priority Queue), Minimum Spanning Tree
**Tags:**

**LeetCode:** [Problem 1724](https://leetcode.com/problems/checking-existence-of-edge-length-limited-paths-ii/description/)

## Problem Description

An undirected graph of `n` nodes is defined by `edgeList`, where <code>edgeList[i] = [u<sub>i</sub>, v<sub>i</sub>, dis<sub>i</sub>]</code> denotes an edge between nodes u<sub>i</sub> and v<sub>i</sub> with distance dis<sub>i</sub>. Note that there may be **multiple** edges between two nodes, and the graph may not be connected.

Implement the `DistanceLimitedPathsExist` class:

- `DistanceLimitedPathsExist(int n, int[][] edgeList)` Initializes the class with an undirected graph.
- `boolean query(int p, int q, int limit)` Returns `true` if there exists a path from `p` to `q` such that each edge on the path has a distance **strictly less than** `limit`, and otherwise `false`.

## Examples

### Example 1:

![Example 1](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/1700-1799/1724.Checking%20Existence%20of%20Edge%20Length%20Limited%20Paths%20II/images/messed.png)

```
Input
["DistanceLimitedPathsExist", "query", "query", "query", "query"]
[[6, [[0, 2, 4], [0, 3, 2], [1, 2, 3], [2, 3, 1], [4, 5, 5]]], [2, 3, 2], [1, 3, 3], [2, 0, 3], [0, 5, 6]]
Output
[null, true, false, true, false]

Explanation
DistanceLimitedPathsExist distanceLimitedPathsExist = new DistanceLimitedPathsExist(6, [[0, 2, 4], [0, 3, 2], [1, 2, 3], [2, 3, 1], [4, 5, 5]]);
distanceLimitedPathsExist.query(2, 3, 2); // return true. There is an edge from 2 to 3 of distance 1, which is less than 2.
distanceLimitedPathsExist.query(1, 3, 3); // return false. There is no way to go from 1 to 3 with distances strictly less than 3.
distanceLimitedPathsExist.query(2, 0, 3); // return true. There is a way to go from 2 to 0 with distance < 3: travel from 2 to 3 to 0.
distanceLimitedPathsExist.query(0, 5, 6); // return false. There are no paths from 0 to 5.
```

## Constraints

- <code>2 <= n <= 10<sup>4</sup></code>
- <code>0 <= edgeList.length <= 10<sup>4</sup></code>
- `edgeList[i].length == 3`
- <code>0 <= u<sub>i</sub>, v<sub>i</sub>, p, q <= n-1</code>
- <code>u<sub>i</sub> != v<sub>i</sub></code>
- `p != q`
- <code>1 <= dis<sub>i</sub>, limit <= 10<sup>9</sup></code>
- At most <code>10<sup>4</sup></code> calls will be made to `query`.
