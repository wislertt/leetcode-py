class Solution:
    # Time: O(m * n * 2^n) for m = len(cost) and n = len(cost[0])
    # Space: O(2^n + m)
    def connect_two_groups(self, cost: list[list[int]]) -> int:
        n = len(cost[0])
        size = 1 << n
        unreachable = 1_000_000
        # best[mask]: cheapest way to connect the rows so far, covering the columns in mask
        best = [0] + [unreachable] * (size - 1)
        for row in cost:
            current = [unreachable] * size
            for mask in range(size):
                for j, price in enumerate(row):
                    # current[mask] means this row already has an edge, so it adds one more
                    total = min(best[mask], current[mask]) + price
                    target = mask | 1 << j
                    if total < current[target]:
                        current[target] = total
            best = current

        # A column left uncovered takes its cheapest row
        cheapest = [min(column) for column in zip(*cost, strict=True)]
        return min(
            value + sum(price for j, price in enumerate(cheapest) if not mask >> j & 1)
            for mask, value in enumerate(best)
        )
