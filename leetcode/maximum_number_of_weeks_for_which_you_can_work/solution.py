class Solution:
    # Time: O(n)
    # Space: O(1)
    def number_of_weeks(self, milestones: list[int]) -> int:
        top, total = max(milestones), sum(milestones)
        rest = total - top
        # The largest project can only be interleaved with the rest, one gap each
        return min(total, 2 * rest + 1)
