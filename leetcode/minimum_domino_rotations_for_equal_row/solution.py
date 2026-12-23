class Solution:
    # Time: O(n)
    # Space: O(1)
    def min_domino_rotations(self, tops: list[int], bottoms: list[int]) -> int:
        # The shared value must appear on the first domino
        for target in (tops[0], bottoms[0]):
            top_rotations = bottom_rotations = 0
            for top, bottom in zip(tops, bottoms, strict=True):
                if target not in (top, bottom):
                    break
                top_rotations += top != target
                bottom_rotations += bottom != target
            else:
                # If both first values work, the rows mirror each other and cost the same
                return min(top_rotations, bottom_rotations)
        return -1
