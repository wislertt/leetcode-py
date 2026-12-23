class Solution:
    # Time: O(n)
    # Space: O(1)
    def k_length_apart(self, nums: list[int], k: int) -> bool:
        gap = k
        for num in nums:
            if num == 0:
                gap += 1
            elif gap < k:
                return False
            else:
                gap = 0
        return True
