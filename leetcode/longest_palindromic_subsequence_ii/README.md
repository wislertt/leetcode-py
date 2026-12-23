# Longest Palindromic Subsequence II

**Difficulty:** Medium
**Topics:** String, Dynamic Programming
**Tags:**

**LeetCode:** [Problem 1682](https://leetcode.com/problems/longest-palindromic-subsequence-ii/description/)

## Problem Description

A subsequence of a string `s` is considered a **good palindromic subsequence** if:

- It is a subsequence of `s`.
- It is a palindrome (has the same value if reversed).
- It has an **even** length.
- No two consecutive characters are equal, except the two middle ones.

For example, if `s = "abcabcabb"`, then `"abba"` is considered a **good palindromic subsequence**, while `"bcb"` (not even length) and `"bbbb"` (has equal consecutive characters) are not.

Given a string `s`, return _the **length** of the **longest good palindromic subsequence** in_ `s`.

## Examples

### Example 1:

```
Input: s = "bbabab"
Output: 4
Explanation: The longest good palindromic subsequence of s is "baab".
```

### Example 2:

```
Input: s = "dcbccacdb"
Output: 4
Explanation: The longest good palindromic subsequence of s is "dccd".
```

## Constraints

- `1 <= s.length <= 250`
- `s` consists of lowercase English letters.
