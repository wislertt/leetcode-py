# Snakes and Ladders

**Difficulty:** Medium
**Topics:** Array, Breadth-First Search, Matrix
**Tags:** neetcode

**LeetCode:** [Problem 909](https://leetcode.com/problems/snakes-and-ladders/description/)

## Problem Description

You are given an `n x n` integer matrix `board` where the cells are labeled from `1` to <code>n<sup>2</sup></code> in a [**Boustrophedon style**](https://en.wikipedia.org/wiki/Boustrophedon) starting from the bottom left of the board (i.e. `board[n - 1][0]`) and alternating direction each row.

You start on square `1` of the board. In each move, starting from square `curr`, do the following:

- Choose a destination square `next` with a label in the range <code>[curr + 1, min(curr + 6, n<sup>2</sup>)]</code>.
    - This choice simulates the result of a standard **6-sided die roll**: i.e., there are always at most 6 destinations, regardless of the size of the board.
- If `next` has a snake or ladder, you **must** move to the destination of that snake or ladder. Otherwise, you move to `next`.
- The game ends when you reach the square <code>n<sup>2</sup></code>.

A board square on row `r` and column `c` has a snake or ladder if `board[r][c] != -1`. The destination of that snake or ladder is `board[r][c]`. Squares `1` and <code>n<sup>2</sup></code> are not the starting points of a snake or ladder.

Note that you only take a snake or ladder at most once per dice roll. If the destination to a snake or ladder is the start of another snake or ladder, you do **not** follow the subsequent snake or ladder.

- For example, suppose the board is `[[-1,4],[-1,3]]`, and on the first move, your destination square is `2`. You follow the ladder at square `2` to square `3`, but do **not** follow the subsequent ladder at square `3` to square `4`.

Return _the least number of dice rolls required to reach the square_ <code>n<sup>2</sup></code>_. If it is not possible to reach the square, return_ `-1`.

## Examples

### Example 1:

![Example 1](https://assets.leetcode.com/uploads/2018/09/23/snakes.png)

```
Input: board = [[-1,-1,-1,-1,-1,-1],[-1,-1,-1,-1,-1,-1],[-1,-1,-1,-1,-1,-1],[-1,35,-1,-1,13,-1],[-1,-1,-1,-1,-1,-1],[-1,15,-1,-1,-1,-1]]
Output: 4
Explanation:
In the beginning, you start at square 1 = [5,0].
You decide to move to square 2 = [5,1], and must take the ladder at square 2 to go to square 15 = [3,0].
You decide to move to square 17 = [3,4], and must take the snake at square 17 to go to square 13 = [3,1].
You decide to move to square 18 = [3,5], and must take the board at square 18 to go to square 36 = [0,5].
You have 4 dice rolls to reach square 36, so return 4.
```

### Example 2:

```
Input: board = [[-1,-1],[-1,3]]
Output: 1
```

## Constraints

- n == board.length == board[i].length
- 2 <= n <= 20
- board[i][j] is either -1 or in the range [1, n^2].
- The squares labeled 1 and n^2 are not the starting points of any snake or ladder.
