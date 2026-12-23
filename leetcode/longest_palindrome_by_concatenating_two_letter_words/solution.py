from collections import Counter


class Solution:
    # Time: O(n)
    # Space: O(1), at most 26 * 26 distinct words are counted
    def longest_palindrome(self, words: list[str]) -> int:
        count = Counter(words)
        length = 0
        has_center = False
        for word, total in count.items():
            mirror = word[::-1]
            if word == mirror:
                length += total // 2 * 4
                has_center = has_center or total % 2 == 1
            elif word < mirror:
                length += min(total, count[mirror]) * 4
        return length + 2 if has_center else length
