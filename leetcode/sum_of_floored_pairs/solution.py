class Solution:
    # Time: O(n + M log M), M = max(nums)
    # Space: O(M)
    def sum_of_floored_pairs(self, nums: list[int]) -> int:
        largest = max(nums)
        counts = [0] * (largest + 1)
        for num in nums:
            counts[num] += 1
        prefix = [0] * (largest + 1)
        for value in range(1, largest + 1):
            prefix[value] = prefix[value - 1] + counts[value]

        total = 0
        for divisor in range(1, largest + 1):
            if not counts[divisor]:
                continue
            for quotient, low in enumerate(range(divisor, largest + 1, divisor), start=1):
                high = min(low + divisor - 1, largest)
                total += counts[divisor] * quotient * (prefix[high] - prefix[low - 1])
        return total % 1_000_000_007
