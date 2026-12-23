class Solution:
    # Time: O(n^2)
    # Space: O(n)
    def max_height(self, cuboids: list[list[int]]) -> int:
        # With each cuboid's sides sorted, the longest side is the best height for every one used.
        boxes = sorted(sorted(cuboid) for cuboid in cuboids)
        best: list[int] = []
        for i, (_, length, height) in enumerate(boxes):
            below = max(
                (best[j] for j in range(i) if boxes[j][1] <= length and boxes[j][2] <= height),
                default=0,
            )
            best.append(below + height)
        return max(best)
