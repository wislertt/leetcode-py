class Solution:
    # Time: O(n)
    # Space: O(n)
    def valid_subarrays(self, nums: list[int]) -> int:
        result = 0
        valid_starts: list[int] = []

        for num in nums:
            while valid_starts and valid_starts[-1] > num:
                valid_starts.pop()
            valid_starts.append(num)
            result += len(valid_starts)

        return result
