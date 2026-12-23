class Solution:
    # Time: O(n)
    # Space: O(n)
    def max_non_overlapping(self, nums: list[int], target: int) -> int:
        count = 0
        prefix = 0
        seen = {0}
        for num in nums:
            prefix += num
            # cut at the earliest possible end, then start a new segment
            if prefix - target in seen:
                count += 1
                prefix = 0
                seen = {0}
            else:
                seen.add(prefix)
        return count
