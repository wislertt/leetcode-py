class Solution:
    # Time: O(n^3)
    # Space: O(n)
    def num_points(self, darts: list[list[int]], r: int) -> int:
        best = 1
        # Some best board has two darts on its edge, so try both such boards of every pair
        for i, (x, y) in enumerate(darts):
            for other_x, other_y in darts[i + 1 :]:
                dx, dy = other_x - x, other_y - y
                squared = dx * dx + dy * dy
                if squared > 4 * r * r:
                    continue
                # Integers only: every float tolerance tried counted a dart just off the board
                root = squared * (4 * r * r - squared)
                for side in (1, -1):
                    count = 0
                    for px, py in darts:
                        ux, uy = px - x, py - y
                        # The dart is on the board exactly when a <= b * sqrt(root)
                        a = (ux * (ux - dx) + uy * (uy - dy)) * squared
                        b = side * (dx * uy - dy * ux)
                        if b >= 0:
                            count += a <= 0 or a * a <= b * b * root
                        else:
                            count += a <= 0 and a * a >= b * b * root
                    best = max(best, count)
        return best
