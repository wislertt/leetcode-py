class Solution:
    # Time: O(n)
    # Space: O(1)
    def nearest_valid_point(self, x: int, y: int, points: list[list[int]]) -> int:
        best_index = -1
        best_distance = -1
        for index, (a, b) in enumerate(points):
            if a != x and b != y:
                continue
            distance = abs(a - x) + abs(b - y)
            if best_index == -1 or distance < best_distance:
                best_index, best_distance = index, distance
        return best_index
