# Design Most Recently Used Queue

**Difficulty:** Medium
**Topics:** Array, Linked List, Divide and Conquer, Design, Simulation, Doubly-Linked List, Sqrt Decomposition, Treap, Splay Tree
**Tags:**

**LeetCode:** [Problem 1756](https://leetcode.com/problems/design-most-recently-used-queue/description/)

## Problem Description

Design a queue-like data structure that moves the most recently used element to the end of the queue.

Implement the `MRUQueue` class:

- `MRUQueue(int n)` constructs the `MRUQueue` with `n` elements: `[1,2,3,...,n]`.
- `int fetch(int k)` moves the `k`<sup>th</sup> element **(1-indexed)** to the end of the queue and returns it.

## Examples

### Example 1:

```
Input:
["MRUQueue", "fetch", "fetch", "fetch", "fetch"]
[[8], [3], [5], [2], [8]]
Output:
[null, 3, 6, 2, 2]
Explanation:
MRUQueue mRUQueue = new MRUQueue(8); // [1,2,3,4,5,6,7,8]
mRUQueue.fetch(3); // returns 3, queue is [1,2,4,5,6,7,8,3]
mRUQueue.fetch(5); // returns 6, queue is [1,2,4,5,7,8,3,6]
mRUQueue.fetch(2); // returns 2, queue is [1,4,5,7,8,3,6,2]
mRUQueue.fetch(8); // 2 is already at the end, so just return it
```

## Constraints

- `1 <= n <= 2000`
- `1 <= k <= n`
- At most `2000` calls will be made to `fetch`.

**Follow up:** Finding an `O(n)` algorithm per `fetch` is a bit easy. Can you find an algorithm with a better complexity for each `fetch` call?
