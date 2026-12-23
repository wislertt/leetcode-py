# Longest Chunked Palindrome Decomposition

**Difficulty:** Hard
**Topics:** Two Pointers, String, Dynamic Programming, Greedy, Rolling Hash, Hash Function
**Tags:**

**LeetCode:** [Problem 1147](https://leetcode.com/problems/longest-chunked-palindrome-decomposition/description/)

## Problem Description

You are given a string `text`. You should split it to k substrings <code>(subtext<sub>1</sub>, subtext<sub>2</sub>, ..., subtext<sub>k</sub>)</code> such that:

- <code>subtext<sub>i</sub></code> is a **non-empty** string.
- The concatenation of all the substrings is equal to `text` (i.e., <code>subtext<sub>1</sub> + subtext<sub>2</sub> + ... + subtext<sub>k</sub> == text</code>).
- <code>subtext<sub>i</sub> == subtext<sub>k - i + 1</sub></code> for all valid values of `i` (i.e., `1 <= i <= k`).

Return the largest possible value of `k`.

## Examples

### Example 1:

```
Input: text = "ghiabcdefhelloadamhelloabcdefghi"
Output: 7
Explanation: We can split the string on "(ghi)(abcdef)(hello)(adam)(hello)(abcdef)(ghi)".
```

### Example 2:

```
Input: text = "merchant"
Output: 1
Explanation: We can split the string on "(merchant)".
```

### Example 3:

```
Input: text = "antaprezatepzapreanta"
Output: 11
Explanation: We can split the string on "(a)(nt)(a)(pre)(za)(tep)(za)(pre)(a)(nt)(a)".
```

## Constraints

- `1 <= text.length <= 1000`
- `text` consists only of lowercase English characters.
