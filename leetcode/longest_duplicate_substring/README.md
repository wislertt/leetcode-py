# Longest Duplicate Substring

**Difficulty:** Hard
**Topics:** String, Binary Search, Sliding Window, Rolling Hash, Suffix Array, Hash Function, Suffix Automaton, Suffix Tree, Z Algorithm, Boyer–Moore String-Search Algorithm
**Tags:**

**LeetCode:** [Problem 1044](https://leetcode.com/problems/longest-duplicate-substring/description/)

## Problem Description

Given a string `s`, consider all _duplicated substrings_: (contiguous) substrings of s that occur 2 or more times. The occurrences may overlap.

Return **any** duplicated substring that has the longest possible length. If `s` does not have a duplicated substring, the answer is `""`.

## Examples

### Example 1:

```
Input: s = "banana"
Output: "ana"
```

### Example 2:

```
Input: s = "abcd"
Output: ""
```

## Constraints

- `2 <= s.length <= 3 * 10^4`
- `s` consists of lowercase English letters.
