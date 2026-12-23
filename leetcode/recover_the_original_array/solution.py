from collections import Counter


class Solution:
    # Time: O(n^2): sorting is O(n log n), then up to 2n candidate gaps cost O(n) each
    # Space: O(n) for the sorted copy, the counts and the answer
    def recover_array(self, nums: list[int]) -> list[int]:
        values = sorted(nums)
        counts = Counter(values)
        for partner in values[1:]:
            gap = partner - values[0]
            if gap == 0 or gap % 2:
                continue
            remaining = counts.copy()
            result: list[int] = []
            for value in values:
                if not remaining[value]:
                    continue
                if not remaining[value + gap]:
                    break
                remaining[value] -= 1
                remaining[value + gap] -= 1
                result.append(value + gap // 2)
            else:
                return result
        return []
