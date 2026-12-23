from collections import Counter


class Solution:
    # Time: O(n)
    # Space: O(1), at most 26 distinct letters are stored
    def num_splits(self, s: str) -> int:
        left: set[str] = set()
        right = Counter(s)
        good = 0
        for char in s:
            left.add(char)
            right[char] -= 1
            if not right[char]:
                del right[char]
            good += len(left) == len(right)
        return good
