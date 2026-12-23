from graphlib import CycleError, TopologicalSorter


class Solution:
    # Time: O(C * m * n) for C colors: one pass for the boxes, one box scan per color
    # Space: O(C^2 + m + n) for the color cover graph and the row slices
    def is_printable(self, target_grid: list[list[int]]) -> bool:
        boxes: dict[int, tuple[int, int, int, int]] = {}
        for r, row in enumerate(target_grid):
            for c, color in enumerate(row):
                top, bottom, left, right = boxes.get(color, (r, r, c, c))
                boxes[color] = (top, max(bottom, r), min(left, c), max(right, c))

        # Every other color inside a box was printed after the box's color
        covered_by: dict[int, set[int]] = {}
        for color, (top, bottom, left, right) in boxes.items():
            inside: set[int] = set()
            for row in target_grid[top : bottom + 1]:
                inside.update(row[left : right + 1])
            covered_by[color] = inside - {color}

        try:
            TopologicalSorter(covered_by).prepare()
        except CycleError:
            return False
        return True
