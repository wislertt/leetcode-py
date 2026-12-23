class Solution:
    # Time: O(n)
    # Space: O(n), a count map of O(min(n, k)) and an output of O(n - k + 1)
    def distinct_numbers(self, nums: list[int], k: int) -> list[int]:
        counts: dict[int, int] = {}
        result: list[int] = []
        for i, num in enumerate(nums):
            counts[num] = counts.get(num, 0) + 1
            if i >= k:
                leaving = nums[i - k]
                counts[leaving] -= 1
                if counts[leaving] == 0:
                    del counts[leaving]
            if i >= k - 1:
                result.append(len(counts))
        return result
