from collections import Counter
from itertools import pairwise


class Solution:
    # Time: O(n)
    # Space: O(u), u = distinct values that follow key
    def most_frequent(self, nums: list[int], key: int) -> int:
        counts = Counter(target for prev, target in pairwise(nums) if prev == key)
        return counts.most_common(1)[0][0]
