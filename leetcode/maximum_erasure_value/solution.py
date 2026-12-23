class Solution:
    # Time: O(n)
    # Space: O(n)
    def maximum_unique_subarray(self, nums: list[int]) -> int:
        last_seen: dict[int, int] = {}
        prefix = [0]
        start = best = 0
        for i, num in enumerate(nums):
            start = max(start, last_seen.get(num, -1) + 1)
            last_seen[num] = i
            prefix.append(prefix[-1] + num)
            best = max(best, prefix[-1] - prefix[start])
        return best
