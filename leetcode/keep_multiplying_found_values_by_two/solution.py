class Solution:
    # Time: O(n + log m), n = len(nums), m = max(nums)
    # Space: O(n)
    def find_final_value(self, nums: list[int], original: int) -> int:
        found = set(nums)
        while original in found:
            original *= 2
        return original
