class Solution:
    # Time: O(n^2 * k) for n houses and k mailboxes, the O(n log n) sort included
    # Space: O(n^2)
    def min_distance(self, houses: list[int], k: int) -> int:
        ordered = sorted(houses)
        n = len(ordered)

        # cost[left][right]: distance for one mailbox serving ordered[left..right]
        cost = [[0] * n for _ in range(n)]
        for left in range(n - 2, -1, -1):
            for right in range(left + 1, n):
                cost[left][right] = cost[left + 1][right - 1] + ordered[right] - ordered[left]

        # best[end]: minimum distance for the first end + 1 houses
        best = cost[0][:]
        for _ in range(k - 1):
            best = [
                min((best[start - 1] + cost[start][end] for start in range(1, end + 1)), default=0)
                for end in range(n)
            ]
        return best[-1]
