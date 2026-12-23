class Solution:
    # Time: O(1)
    # Space: O(1)
    def check_overlap(
        self, radius: int, x_center: int, y_center: int, x1: int, y1: int, x2: int, y2: int
    ) -> bool:
        # The rectangle point nearest the center is the center clamped to each side range
        dx = x_center - min(max(x_center, x1), x2)
        dy = y_center - min(max(y_center, y1), y2)
        return dx * dx + dy * dy <= radius * radius
