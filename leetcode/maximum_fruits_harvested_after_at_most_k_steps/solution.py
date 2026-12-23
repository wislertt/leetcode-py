class Solution:
    # Time: O(n)
    # Space: O(1)
    def max_total_fruits(self, fruits: list[list[int]], start_pos: int, k: int) -> int:
        best = total = left = 0
        for right, (right_pos, amount) in enumerate(fruits):
            total += amount
            while left <= right:
                left_pos = fruits[left][0]
                turn = min(abs(start_pos - left_pos), abs(start_pos - right_pos))
                if right_pos - left_pos + turn <= k:
                    break
                total -= fruits[left][1]
                left += 1
            best = max(best, total)
        return best
