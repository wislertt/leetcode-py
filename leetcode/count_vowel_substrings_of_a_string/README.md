# Count Vowel Substrings of a String

**Difficulty:** Easy
**Topics:** Hash Table, String
**Tags:**

**LeetCode:** [Problem 2062](https://leetcode.com/problems/count-vowel-substrings-of-a-string/description/)

## Problem Description

A **substring** is a contiguous (non-empty) sequence of characters within a string.

A **vowel substring** is a substring that **only** consists of vowels (`'a'`, `'e'`, `'i'`, `'o'`, and `'u'`) and has **all five** vowels present in it.

Given a string `word`, return _the number of **vowel substrings** in_ `word`.

## Examples

### Example 1:

```
Input: word = "aeiouu"
Output: 2
Explanation: The vowel substrings of word are "aeiou" and "aeiouu".
```

### Example 2:

```
Input: word = "unicornarihan"
Output: 0
Explanation: Not all 5 vowels are present, so there are no vowel substrings.
```

### Example 3:

```
Input: word = "cuaieuouac"
Output: 7
Explanation: The vowel substrings of word are "uaieuo", "uaieuou", "uaieuoua",
"aieuo", "aieuou", "aieuoua" and "ieuoua".
```

## Constraints

- `1 <= word.length <= 100`
- `word` consists of lowercase English letters only.
