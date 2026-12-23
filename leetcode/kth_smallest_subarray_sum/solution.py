class Solution:
    # Time: O(n log S), S = sum(nums)
    # Space: O(1)
    def kth_smallest_subarray_sum(self, nums: list[int], k: int) -> int:
        low, high = 1, sum(nums)
        while low < high:
            mid = (low + high) // 2
            window = left = count = 0
            for right, value in enumerate(nums):
                window += value
                while window > mid:
                    window -= nums[left]
                    left += 1
                count += right - left + 1
            if count >= k:
                high = mid
            else:
                low = mid + 1
        return low
