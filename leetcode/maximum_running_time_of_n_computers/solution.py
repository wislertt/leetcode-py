class Solution:
    # Time: O(m log m) for m batteries (sorting, then at most min(n, m) pops)
    # Space: O(m) for the sorted copy
    def max_run_time(self, n: int, batteries: list[int]) -> int:
        ordered = sorted(batteries)
        total = sum(ordered)
        # A battery above the average powers one computer for the whole run, so set both aside
        while ordered[-1] > total // n:
            total -= ordered.pop()
            n -= 1
        return total // n
