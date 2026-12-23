class Solution:
    # Time: O(n)
    # Space: O(n) for the output
    def target_indices(self, nums: list[int], target: int) -> list[int]:
        smaller = 0
        equal = 0
        for num in nums:
            if num < target:
                smaller += 1
            elif num == target:
                equal += 1
        return list(range(smaller, smaller + equal))
