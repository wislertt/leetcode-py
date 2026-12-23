class Solution:
    # Time: O(n + m), n = len(nums), m = length of the decompressed list
    # Space: O(m) for the output
    def decompress_rle_list(self, nums: list[int]) -> list[int]:
        result: list[int] = []
        for i in range(0, len(nums), 2):
            result.extend([nums[i + 1]] * nums[i])
        return result
