import itertools


class Solution:
    # Time: O(n)
    # Space: O(n)
    def min_moves(self, nums: list[int], k: int) -> int:
        # Zeros before each one: gathering ones means moving these values to their median
        gaps: list[int] = []
        for i, value in enumerate(nums):
            if value == 1:
                gaps.append(i - len(gaps))
        prefix = list(itertools.accumulate(gaps, initial=0))
        left, right = k // 2, (k - 1) // 2
        best = -1
        for start in range(len(gaps) - k + 1):
            mid = start + left
            below = gaps[mid] * left - (prefix[mid] - prefix[start])
            above = prefix[start + k] - prefix[mid + 1] - gaps[mid] * right
            if best < 0 or below + above < best:
                best = below + above
        return best
