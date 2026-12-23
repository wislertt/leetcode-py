class Solution:
    # Time: O(n log m) for n = len(nums), m = max(nums)
    # Space: O(1)
    def smallest_divisor(self, nums: list[int], threshold: int) -> int:
        low, high = 1, max(nums)
        while low < high:
            mid = (low + high) // 2
            if sum((num + mid - 1) // mid for num in nums) <= threshold:
                high = mid
            else:
                low = mid + 1
        return low
