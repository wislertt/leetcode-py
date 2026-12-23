# Distance to a Cycle in Undirected Graph

**Difficulty:** Hard
**Topics:** Depth-First Search, Breadth-First Search, Graph Theory, Topological Sort

**LeetCode:** [Problem 2204](https://leetcode.com/problems/distance-to-a-cycle-in-undirected-graph/description/)

## Problem Description

You are given a positive integer `n` representing the number of nodes in a **connected undirected graph** containing **exactly one** cycle. The nodes are numbered from `0` to `n - 1` (**inclusive**).

You are also given a 2D integer array `edges`, where <code>edges[i] = [node1<sub>i</sub>, node2<sub>i</sub>]</code> denotes that there is a **bidirectional** edge connecting <code>node1<sub>i</sub></code> and <code>node2<sub>i</sub></code> in the graph.

The distance between two nodes `a` and `b` is defined to be the **minimum** number of edges that are needed to go from `a` to `b`.

Return _an integer array_ `answer` _of size_ `n`_, where_ `answer[i]` _is the_ **minimum** _distance between the_ i<sup>th</sup> _node and_ **any** _node in the cycle._

## Examples

### Example 1:

![Example 1](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/2200-2299/2204.Distance%20to%20a%20Cycle%20in%20Undirected%20Graph/images/image-20220315154238-1.png)

```
Input: n = 7, edges = [[1,2],[2,4],[4,3],[3,1],[0,1],[5,2],[6,5]]
Output: [1,0,0,0,0,1,2]
Explanation:
The nodes 1, 2, 3, and 4 form the cycle.
The distance from 0 to 1 is 1.
The distance from 1 to 1 is 0.
The distance from 2 to 2 is 0.
The distance from 3 to 3 is 0.
The distance from 4 to 4 is 0.
The distance from 5 to 2 is 1.
The distance from 6 to 2 is 2.
```

### Example 2:

![Example 2](https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/2200-2299/2204.Distance%20to%20a%20Cycle%20in%20Undirected%20Graph/images/image-20220315154634-1.png)

```
Input: n = 9, edges = [[0,1],[1,2],[0,2],[2,6],[6,7],[6,8],[0,3],[3,4],[3,5]]
Output: [0,0,0,1,2,2,1,2,2]
Explanation:
The nodes 0, 1, and 2 form the cycle.
The distance from 0 to 0 is 0.
The distance from 1 to 1 is 0.
The distance from 2 to 2 is 0.
The distance from 3 to 0 is 1.
The distance from 4 to 0 is 2.
The distance from 5 to 0 is 2.
The distance from 6 to 2 is 1.
The distance from 7 to 2 is 2.
The distance from 8 to 2 is 2.
```

## Constraints

- <code>3 <= n <= 10<sup>5</sup></code>
- `edges.length == n`
- `edges[i].length == 2`
- <code>0 <= node1<sub>i</sub>, node2<sub>i</sub> <= n - 1</code>
- <code>node1<sub>i</sub> != node2<sub>i</sub></code>
- The graph is connected.
- The graph has exactly one cycle.
- There is at most one edge between any pair of vertices.
