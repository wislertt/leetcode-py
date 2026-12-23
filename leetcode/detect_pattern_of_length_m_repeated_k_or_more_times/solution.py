class Solution:
    # Time: O(n) for n = len(arr), independent of m and k
    # Space: O(1)
    def contains_pattern(self, arr: list[int], m: int, k: int) -> bool:
        target = (k - 1) * m
        streak = 0
        for i in range(len(arr) - m):
            streak = streak + 1 if arr[i] == arr[i + m] else 0
            if streak == target:
                return True
        return False
