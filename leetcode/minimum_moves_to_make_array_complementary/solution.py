class Solution:
    # Time: O(n + limit)
    # Space: O(limit)
    def min_moves(self, nums: list[int], limit: int) -> int:
        # delta[t] is the change in total moves when the target sum goes from t - 1 to t
        delta = [0] * (2 * limit + 2)
        half = len(nums) // 2
        delta[2] = 2 * half
        for i in range(half):
            low, high = sorted((nums[i], nums[-1 - i]))
            delta[low + 1] -= 1
            delta[low + high] -= 1
            delta[low + high + 1] += 1
            delta[high + limit + 1] += 1

        moves = 0
        best = len(nums)
        for target in range(2, 2 * limit + 1):
            moves += delta[target]
            best = min(best, moves)
        return best
