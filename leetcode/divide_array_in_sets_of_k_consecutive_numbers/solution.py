from collections import Counter


class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def is_possible_divide(self, nums: list[int], k: int) -> bool:
        if len(nums) % k:
            return False

        counts = Counter(nums)
        for start in sorted(counts):
            need = counts[start]
            if need == 0:
                continue
            for value in range(start, start + k):
                if counts[value] < need:
                    return False
                counts[value] -= need
        return True
