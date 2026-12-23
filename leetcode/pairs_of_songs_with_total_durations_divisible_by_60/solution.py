class Solution:
    # Time: O(n)
    # Space: O(1), one counter per remainder
    def num_pairs_divisible_by_60(self, time: list[int]) -> int:
        remainders = [0] * 60
        pairs = 0
        for duration in time:
            pairs += remainders[-duration % 60]
            remainders[duration % 60] += 1
        return pairs
