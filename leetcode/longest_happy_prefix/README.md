# Longest Happy Prefix

**Difficulty:** Hard
**Topics:** String, Rolling Hash, String Matching, Hash Function, Z Algorithm, Knuth–Morris–Pratt Algorithm
**Tags:**

**LeetCode:** [Problem 1392](https://leetcode.com/problems/longest-happy-prefix/description/)

## Problem Description

A string is called a **happy prefix** if it is a **non-empty** prefix which is also a suffix (excluding itself).

Given a string `s`, return _the **longest happy prefix** of_ `s`. Return an empty string `""` if no such prefix exists.

## Examples

### Example 1:

```
Input: s = "level"
Output: "l"
Explanation: s contains 4 prefix excluding itself ("l", "le", "lev", "leve"), and suffix ("l", "el", "vel", "evel"). The largest prefix which is also suffix is given by "l".
```

### Example 2:

```
Input: s = "ababab"
Output: "abab"
Explanation: "abab" is the largest prefix which is also suffix. They can overlap in the original string.
```

## Constraints

- <code>1 <= s.length <= 10<sup>5</sup></code>
- `s` contains only lowercase English letters.
