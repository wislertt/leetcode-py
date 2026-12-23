class Solution:
    # Time: O(n)
    # Space: O(1)
    def num_times_all_blue(self, flips: list[int]) -> int:
        high = count = 0
        for step, bit in enumerate(flips, 1):
            high = max(high, bit)
            count += high == step
        return count
