# Minimum Cost to Reach City With Discounts

**Difficulty:** Medium
**Topics:** Graph Theory, Heap (Priority Queue), Shortest Path, Dijkstra's Algorithm
**Tags:**

**LeetCode:** [Problem 2093](https://leetcode.com/problems/minimum-cost-to-reach-city-with-discounts/description/)

## Problem Description

A series of highways connect `n` cities numbered from `0` to `n - 1`. You are given a 2D integer array `highways` where <code>highways[i] = [city1<sub>i</sub>, city2<sub>i</sub>, toll<sub>i</sub>]</code> indicates that there is a highway that connects <code>city1<sub>i</sub></code> and <code>city2<sub>i</sub></code>, allowing a car to go from <code>city1<sub>i</sub></code> to <code>city2<sub>i</sub></code> **and vice versa** for a cost of <code>toll<sub>i</sub></code>.

You are also given an integer `discounts` which represents the number of discounts you have. You can use a discount to travel across the i<sup>th</sup> highway for a cost of <code>toll<sub>i</sub> / 2</code> (**integer division**). Each discount may only be used **once**, and you can only use at most **one** discount per highway.

Return _the **minimum total cost** to go from city_ `0` _to city_ `n - 1`_, or_ `-1` _if it is not possible to go from city_ `0` _to city_ `n - 1`_._

## Examples

### Example 1:

![Example 1](https://assets.leetcode.com/uploads/2021/11/29/image-20211129222429-1.png)

```
Input: n = 5, highways = [[0,1,4],[2,1,3],[1,4,11],[3,2,3],[3,4,2]], discounts = 1
Output: 9
Explanation:
Go from 0 to 1 for a cost of 4.
Go from 1 to 4 and use a discount for a cost of 11 / 2 = 5.
The minimum cost to go from 0 to 4 is 4 + 5 = 9.
```

### Example 2:

![Example 2](https://assets.leetcode.com/uploads/2021/11/29/image-20211129222650-4.png)

```
Input: n = 4, highways = [[1,3,17],[1,2,7],[3,2,5],[0,1,6],[3,0,20]], discounts = 20
Output: 8
Explanation:
Go from 0 to 1 and use a discount for a cost of 6 / 2 = 3.
Go from 1 to 2 and use a discount for a cost of 7 / 2 = 3.
Go from 2 to 3 and use a discount for a cost of 5 / 2 = 2.
The minimum cost to go from 0 to 3 is 3 + 3 + 2 = 8.
```

### Example 3:

![Example 3](https://assets.leetcode.com/uploads/2021/11/29/image-20211129222531-3.png)

```
Input: n = 4, highways = [[0,1,3],[2,3,2]], discounts = 0
Output: -1
Explanation:
It is impossible to go from 0 to 3 so return -1.
```

## Constraints

- `2 <= n <= 1000`
- `1 <= highways.length <= 1000`
- `highways[i].length == 3`
- <code>0 <= city1<sub>i</sub>, city2<sub>i</sub> <= n - 1</code>
- <code>city1<sub>i</sub> != city2<sub>i</sub></code>
- <code>0 <= toll<sub>i</sub> <= 10<sup>5</sup></code>
- `0 <= discounts <= 500`
- There are no duplicate highways.
