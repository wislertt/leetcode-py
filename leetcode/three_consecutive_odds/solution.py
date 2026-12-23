class Solution:
    # Time: O(n)
    # Space: O(1)
    def three_consecutive_odds(self, arr: list[int]) -> bool:
        streak = 0
        for num in arr:
            streak = streak + 1 if num % 2 else 0
            if streak == 3:
                return True
        return False
