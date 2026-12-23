class Solution:
    # Time: O(n + m) for n points and m rides
    # Space: O(n + m)
    def max_taxi_earnings(self, n: int, rides: list[list[int]]) -> int:
        starting: list[list[tuple[int, int]]] = [[] for _ in range(n + 1)]
        for start, end, tip in rides:
            starting[start].append((end, end - start + tip))

        # best[p] is the most that can be earned driving from point p to point n
        best = [0] * (n + 1)
        for point in range(n - 1, 0, -1):
            best[point] = best[point + 1]
            for end, earning in starting[point]:
                best[point] = max(best[point], earning + best[end])
        return best[1]
