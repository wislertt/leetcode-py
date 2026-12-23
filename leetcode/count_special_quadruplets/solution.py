from collections import Counter


class Solution:
    # Time: O(n^2)
    # Space: O(min(n^2, v)) for v = max(nums), as the keys d - c lie in (-v, v)
    def count_quadruplets(self, nums: list[int]) -> int:
        differences: Counter[int] = Counter()
        total = 0
        # Walk b leftwards, so differences holds nums[d] - nums[c] for every b < c < d
        for b in range(len(nums) - 3, 0, -1):
            c = b + 1
            differences.update(nums[d] - nums[c] for d in range(c + 1, len(nums)))
            total += sum(differences[nums[a] + nums[b]] for a in range(b))
        return total
