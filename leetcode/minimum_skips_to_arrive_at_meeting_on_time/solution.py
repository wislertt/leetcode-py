class Solution:
    # Time: O(n^2)
    # Space: O(n)
    def min_skips(self, dist: list[int], speed: int, hours_before: int) -> int:
        # best[j]: earliest departure for the next road with j skips, in units of 1/speed hours
        best = [0]
        for i in range(len(dist) - 1):
            arrivals = [t + dist[i] for t in best]
            rested = [(t + speed - 1) // speed * speed for t in arrivals]
            best = [
                rested[0],
                *map(min, rested[1:], arrivals[:-1]),
                arrivals[-1],
            ]

        limit = hours_before * speed - dist[-1]
        return next((skips for skips, t in enumerate(best) if t <= limit), -1)
