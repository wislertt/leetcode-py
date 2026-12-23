class Solution:
    # Time: O(n)
    # Space: O(n) for the returned indices, O(1) extra
    def max_score_indices(self, nums: list[int]) -> list[int]:
        score = best = sum(nums)
        indices = [0]
        for i, num in enumerate(nums, start=1):
            score += -1 if num else 1
            if score > best:
                best = score
                indices = [i]
            elif score == best:
                indices.append(i)
        return indices
