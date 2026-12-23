class Solution:
    # Time: O(log n), one step per level
    # Space: O(log n) for the path
    def path_in_zig_zag_tree(self, label: int) -> list[int]:
        path = [label]
        while label > 1:
            row_start = 1 << (label.bit_length() - 1)
            # Adjacent rows run in opposite directions, so mirror the label before halving
            mirrored = 3 * row_start - 1 - label
            label = mirrored // 2
            path.append(label)
        return path[::-1]
