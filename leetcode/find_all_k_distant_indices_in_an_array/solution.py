class Solution:
    # Time: O(n)
    # Space: O(n) for the output
    def find_k_distant_indices(self, nums: list[int], key: int, k: int) -> list[int]:
        result: list[int] = []
        next_index = 0
        for j, num in enumerate(nums):
            if num != key:
                continue
            end = min(len(nums), j + k + 1)
            result.extend(range(max(next_index, j - k), end))
            next_index = end
        return result
