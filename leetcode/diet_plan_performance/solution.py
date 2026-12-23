class Solution:
    # Time: O(n)
    # Space: O(1)
    def diet_plan_performance(self, calories: list[int], k: int, lower: int, upper: int) -> int:
        total = 0
        points = 0
        for right, value in enumerate(calories):
            total += value
            if right >= k:
                total -= calories[right - k]
            if right >= k - 1:
                points += (total > upper) - (total < lower)
        return points
