import itertools


class Solution:
    # Time: O(n + y), n logs and y the span of years (fixed at 101 here)
    # Space: O(y)
    def maximum_population(self, logs: list[list[int]]) -> int:
        first_year, last_year = 1950, 2050
        changes = [0] * (last_year - first_year + 1)
        for birth, death in logs:
            changes[birth - first_year] += 1
            changes[death - first_year] -= 1

        population = list(itertools.accumulate(changes))
        return first_year + population.index(max(population))
