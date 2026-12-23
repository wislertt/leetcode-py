class Solution:
    # Time: O(n log n + n * fuel)
    # Space: O(n * fuel)
    def count_routes(self, locations: list[int], start: int, finish: int, fuel: int) -> int:
        mod = 1_000_000_007
        n = len(locations)
        order = sorted(range(n), key=locations.__getitem__)
        positions = [locations[city] for city in order]
        source, target = order.index(start), order.index(finish)

        # left[f][i]: routes with budget f whose first move goes to a lower position
        left = [[0] * n for _ in range(fuel + 1)]
        right = [[0] * n for _ in range(fuel + 1)]
        ways = [[0] * n for _ in range(fuel + 1)]

        for budget in range(fuel + 1):
            for i in range(1, n):
                gap = positions[i] - positions[i - 1]
                if gap <= budget:
                    rest = budget - gap
                    left[budget][i] = (left[rest][i - 1] + ways[rest][i - 1]) % mod
            for i in range(n - 2, -1, -1):
                gap = positions[i + 1] - positions[i]
                if gap <= budget:
                    rest = budget - gap
                    right[budget][i] = (right[rest][i + 1] + ways[rest][i + 1]) % mod
            for i in range(n):
                ways[budget][i] = (left[budget][i] + right[budget][i] + (i == target)) % mod

        return ways[fuel][source]
