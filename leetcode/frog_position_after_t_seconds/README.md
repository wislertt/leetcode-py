# Frog Position After T Seconds

**Difficulty:** Hard
**Topics:** Tree, Depth-First Search, Breadth-First Search, Graph Theory
**Tags:**

**LeetCode:** [Problem 1377](https://leetcode.com/problems/frog-position-after-t-seconds/description/)

## Problem Description

Given an undirected tree consisting of `n` vertices numbered from `1` to `n`. A frog starts jumping from **vertex 1**. In one second, the frog jumps from its current vertex to another **unvisited** vertex if they are directly connected. The frog can not jump back to a visited vertex. In case the frog can jump to several vertices, it jumps randomly to one of them with the same probability. Otherwise, when the frog can not jump to any unvisited vertex, it jumps forever on the same vertex.

The edges of the undirected tree are given in the array `edges`, where <code>edges[i] = [a<sub>i</sub>, b<sub>i</sub>]</code> means that exists an edge connecting the vertices <code>a<sub>i</sub></code> and <code>b<sub>i</sub></code>.

_Return the probability that after `t` seconds the frog is on the vertex `target`._ Answers within 10<sup>-5</sup> of the actual answer will be accepted.

## Examples

### Example 1:

![Example 1](https://assets.leetcode.com/uploads/2021/12/21/frog1.jpg)

```
Input: n = 7, edges = [[1,2],[1,3],[1,7],[2,4],[2,6],[3,5]], t = 2, target = 4
Output: 0.16666666666666666
Explanation: The frog jumps to vertex 2 with probability 1/3, then to vertex 4 with
probability 1/2, so the answer is 1/3 * 1/2 = 1/6.
```

### Example 2:

![Example 2](https://assets.leetcode.com/uploads/2021/12/21/frog2.jpg)

```
Input: n = 7, edges = [[1,2],[1,3],[1,7],[2,4],[2,6],[3,5]], t = 1, target = 7
Output: 0.3333333333333333
Explanation: The frog starts at vertex 1 and jumps to vertex 7 with probability 1/3
after second 1.
```

## Constraints

- `1 <= n <= 100`
- `edges.length == n - 1`
- `edges[i].length == 2`
- <code>1 <= a<sub>i</sub>, b<sub>i</sub> <= n</code>
- `1 <= t <= 50`
- `1 <= target <= n`
