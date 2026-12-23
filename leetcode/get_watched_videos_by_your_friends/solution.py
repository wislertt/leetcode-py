from collections import Counter


class Solution:
    # Time: O(n + e + m + k log k), e friendships, m videos watched at the level, k distinct
    # Space: O(n + k)
    def watched_videos_by_friends(
        self, watched_videos: list[list[str]], friends: list[list[int]], id: int, level: int
    ) -> list[str]:
        seen = {id}
        frontier = [id]
        for _ in range(level):
            next_frontier: list[int] = []
            for person in frontier:
                for friend in friends[person]:
                    if friend not in seen:
                        seen.add(friend)
                        next_frontier.append(friend)
            frontier = next_frontier

        counts = Counter(video for person in frontier for video in watched_videos[person])
        return sorted(counts, key=lambda video: (counts[video], video))
