class Solution:
    # Time: O(n)
    # Space: O(1)
    def moves_to_make_zigzag(self, nums: list[int]) -> int:
        # moves[p]: cost of making every index of parity p a valley, leaving the peaks untouched
        moves = [0, 0]
        for i, num in enumerate(nums):
            left = nums[i - 1] if i > 0 else num + 1
            right = nums[i + 1] if i + 1 < len(nums) else num + 1
            moves[i % 2] += max(0, num - min(left, right) + 1)
        return min(moves)
