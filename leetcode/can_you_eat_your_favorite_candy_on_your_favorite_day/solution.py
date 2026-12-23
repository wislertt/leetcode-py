from itertools import accumulate


class Solution:
    # Time: O(n + q) for n candy types and q queries
    # Space: O(n + q), prefix sums and the answer
    def can_eat(self, candies_count: list[int], queries: list[list[int]]) -> list[bool]:
        prefix = list(accumulate(candies_count, initial=0))
        return [
            day < prefix[kind + 1] and (day + 1) * cap > prefix[kind] for kind, day, cap in queries
        ]
