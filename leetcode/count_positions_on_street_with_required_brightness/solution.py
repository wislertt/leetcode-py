from itertools import accumulate


class Solution:
    # Time: O(n + m), m = len(lights)
    # Space: O(n)
    def meet_requirement(self, n: int, lights: list[list[int]], requirement: list[int]) -> int:
        diff = [0] * (n + 1)
        for position, reach in lights:
            diff[max(0, position - reach)] += 1
            diff[min(n, position + reach + 1)] -= 1

        return sum(
            brightness >= required
            for brightness, required in zip(accumulate(diff[:n]), requirement, strict=True)
        )
