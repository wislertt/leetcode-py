class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def max_satisfaction(self, satisfaction: list[int]) -> int:
        total = 0
        suffix_sum = 0
        for value in sorted(satisfaction, reverse=True):
            suffix_sum += value
            if suffix_sum <= 0:
                break
            total += suffix_sum
        return total
