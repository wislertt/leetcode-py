import functools


class Solution:
    # m = batch_size, n = len(groups), s = (2n/m + 1)^(m/2) reachable states
    # Time: O(n + m^2 * s)
    # Space: O(m * s)
    def max_happy_groups(self, batch_size: int, groups: list[int]) -> int:
        counts = [0] * batch_size
        for size in groups:
            counts[size % batch_size] += 1

        # A group that fills batches exactly, or a complementary pair, is always worth taking first
        happy = counts[0]
        counts[0] = 0
        for low in range(1, (batch_size + 1) // 2):
            high = batch_size - low
            pairs = min(counts[low], counts[high])
            happy += pairs
            counts[low] -= pairs
            counts[high] -= pairs
        if batch_size % 2 == 0:
            half = batch_size // 2
            happy += counts[half] // 2
            counts[half] %= 2

        @functools.cache
        def best(state: tuple[int, ...], leftover: int) -> int:
            result = -1
            for remainder, count in enumerate(state):
                if count:
                    rest = (*state[:remainder], count - 1, *state[remainder + 1 :])
                    result = max(result, best(rest, (leftover + remainder) % batch_size))
            if result == -1:
                return 0
            return result + (leftover == 0)

        return happy + best(tuple(counts), 0)
