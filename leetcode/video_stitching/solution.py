class Solution:
    # Time: O(n + time)
    # Space: O(time)
    def video_stitching(self, clips: list[list[int]], time: int) -> int:
        furthest = [0] * time
        for start, end in clips:
            if start < time:
                furthest[start] = max(furthest[start], end)

        count = 0
        covered = 0
        reach = 0
        for second in range(time):
            reach = max(reach, furthest[second])
            if second == covered:
                if reach <= second:
                    return -1
                count += 1
                covered = reach

        return count
