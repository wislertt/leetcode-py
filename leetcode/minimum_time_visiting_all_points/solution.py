class Solution:
    # Time: O(n)
    # Space: O(1)
    def min_time_to_visit_all_points(self, points: list[list[int]]) -> int:
        total = 0
        for i in range(1, len(points)):
            dx = abs(points[i][0] - points[i - 1][0])
            dy = abs(points[i][1] - points[i - 1][1])
            total += max(dx, dy)
        return total
