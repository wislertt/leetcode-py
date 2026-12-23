from collections import Counter


class Solution:
    # n = len(nums), L = max len(nums[i]), m = len(target)
    # Time: O(n * L + m^2)
    # Space: O(n * L + m)
    def num_of_pairs(self, nums: list[str], target: str) -> int:
        counts = Counter(nums)
        pairs = 0
        for split in range(1, len(target)):
            prefix, suffix = target[:split], target[split:]
            # An index cannot pair with itself
            pairs += counts[prefix] * (counts[suffix] - (prefix == suffix))
        return pairs
