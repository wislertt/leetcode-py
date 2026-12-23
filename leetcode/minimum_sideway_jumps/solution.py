class Solution:
    # Time: O(n)
    # Space: O(1)
    def min_side_jumps(self, obstacles: list[int]) -> int:
        unreachable = len(obstacles)
        jumps = [1, 0, 1]
        for obstacle in obstacles:
            if obstacle:
                jumps[obstacle - 1] = unreachable
            side_jump = min(jumps) + 1
            for index in range(3):
                if index != obstacle - 1:
                    jumps[index] = min(jumps[index], side_jump)
        return min(jumps)
