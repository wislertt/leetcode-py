# Checking Existence of Edge Length Limited Paths

**Difficulty:** Hard
**Topics:** Array, Two Pointers, Union-Find, Graph Theory, Sorting
**Tags:**

**LeetCode:** [Problem 1697](https://leetcode.com/problems/checking-existence-of-edge-length-limited-paths/description/)

## Problem Description

An undirected graph of `n` nodes is defined by `edgeList`, where <code>edgeList[i] = [u<sub>i</sub>, v<sub>i</sub>, dis<sub>i</sub>]</code> denotes an edge between nodes u<sub>i</sub> and v<sub>i</sub> with distance dis<sub>i</sub>. Note that there may be **multiple** edges between two nodes.

Given an array `queries`, where <code>queries[j] = [p<sub>j</sub>, q<sub>j</sub>, limit<sub>j</sub>]</code>, your task is to determine for each `queries[j]` whether there is a path between p<sub>j</sub> and q<sub>j</sub> such that each edge on the path has a distance **strictly less than** limit<sub>j</sub>.

Return _a **boolean array**_ `answer`, _where_ `answer.length == queries.length` _and the_ j<sup>th</sup> _value of_ `answer` _is_ `true` _if there is a path for_ `queries[j]`, _and_ `false` _otherwise_.

## Examples

### Example 1:

![Example 1](https://assets.leetcode.com/uploads/2020/12/08/h.png)

```
Input: n = 3, edgeList = [[0,1,2],[1,2,4],[2,0,8],[1,0,16]], queries = [[0,1,2],[0,2,5]]
Output: [false,true]
Explanation: The above figure shows the given graph. Note that there are two overlapping edges between 0 and 1 with distances 2 and 16.
For the first query, between 0 and 1 there is no path where each distance is less than 2, thus we return false for this query.
For the second query, there is a path (0 -> 1 -> 2) of two edges with distances less than 5, thus we return true for this query.
```

### Example 2:

![Example 2](https://assets.leetcode.com/uploads/2020/12/08/q.png)

```
Input: n = 5, edgeList = [[0,1,10],[1,2,5],[2,3,9],[3,4,13]], queries = [[0,4,14],[1,4,13]]
Output: [true,false]
Explanation: The above figure shows the given graph.
```

## Constraints

- <code>2 <= n <= 10<sup>5</sup></code>
- <code>1 <= edgeList.length, queries.length <= 10<sup>5</sup></code>
- `edgeList[i].length == 3`
- `queries[j].length == 3`
- <code>0 <= u<sub>i</sub>, v<sub>i</sub>, p<sub>j</sub>, q<sub>j</sub> <= n - 1</code>
- <code>u<sub>i</sub> != v<sub>i</sub></code>
- <code>p<sub>j</sub> != q<sub>j</sub></code>
- <code>1 <= dis<sub>i</sub>, limit<sub>j</sub> <= 10<sup>9</sup></code>
- There may be **multiple** edges between two nodes.
