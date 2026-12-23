# Split Two Strings to Make Palindrome

**Difficulty:** Medium
**Topics:** Two Pointers, String
**Tags:**

**LeetCode:** [Problem 1616](https://leetcode.com/problems/split-two-strings-to-make-palindrome/description/)

## Problem Description

You are given two strings `a` and `b` of the same length. Choose an index and split both strings **at the same index**, splitting `a` into two strings: <code>a<sub>prefix</sub></code> and <code>a<sub>suffix</sub></code> where <code>a = a<sub>prefix</sub> + a<sub>suffix</sub></code>, and splitting `b` into two strings: <code>b<sub>prefix</sub></code> and <code>b<sub>suffix</sub></code> where <code>b = b<sub>prefix</sub> + b<sub>suffix</sub></code>. Check if <code>a<sub>prefix</sub> + b<sub>suffix</sub></code> or <code>b<sub>prefix</sub> + a<sub>suffix</sub></code> forms a palindrome.

When you split a string `s` into <code>s<sub>prefix</sub></code> and <code>s<sub>suffix</sub></code>, either <code>s<sub>suffix</sub></code> or <code>s<sub>prefix</sub></code> is allowed to be empty. For example, if `s = "abc"`, then `"" + "abc"`, `"a" + "bc"`, `"ab" + "c"`, and `"abc" + ""` are valid splits.

Return `true` _if it is possible to form a palindrome string, otherwise return_ `false`.

**Notice** that `x + y` denotes the concatenation of strings `x` and `y`.

## Examples

### Example 1:

```
Input: a = "x", b = "y"
Output: true
Explanation: If either a or b are palindromes the answer is true since you can split in the following way:
aprefix = "", asuffix = "x"
bprefix = "", bsuffix = "y"
Then, aprefix + bsuffix = "" + "y" = "y", which is a palindrome.
```

### Example 2:

```
Input: a = "xbdef", b = "xecab"
Output: false
```

### Example 3:

```
Input: a = "ulacfd", b = "jizalu"
Output: true
Explanation: Split them at index 3:
aprefix = "ula", asuffix = "cfd"
bprefix = "jiz", bsuffix = "alu"
Then, aprefix + bsuffix = "ula" + "alu" = "ulaalu", which is a palindrome.
```

## Constraints

- <code>1 <= a.length, b.length <= 10<sup>5</sup></code>
- `a.length == b.length`
- `a` and `b` consist of lowercase English letters
