class Solution:
    # Time: O(1)
    # Space: O(1)
    def is_boomerang(self, points: list[list[int]]) -> bool:
        (x1, y1), (x2, y2), (x3, y3) = points
        # The cross product is zero for collinear points, and for any two equal points
        return (x2 - x1) * (y3 - y1) != (x3 - x1) * (y2 - y1)
