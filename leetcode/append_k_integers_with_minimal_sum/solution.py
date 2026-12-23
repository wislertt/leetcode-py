class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def minimal_k_sum(self, nums: list[int], k: int) -> int:
        total = k * (k + 1) // 2
        upper = k
        for num in sorted(set(nums)):
            if num > upper:
                break
            upper += 1
            total += upper - num
        return total
