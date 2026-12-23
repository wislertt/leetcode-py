import heapq


class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def minimum_difference(self, nums: list[int]) -> int:
        n = len(nums) // 3

        # prefix[i] is the smallest sum of n elements among the first n + i
        kept = [-x for x in nums[:n]]
        heapq.heapify(kept)
        total = sum(nums[:n])
        prefix = [total]
        for x in nums[n : 2 * n]:
            total += x + heapq.heappushpop(kept, -x)
            prefix.append(total)

        # walk the split leftwards, keeping the largest sum of n elements after it
        largest = nums[2 * n :]
        heapq.heapify(largest)
        total = sum(largest)
        best = prefix[n] - total
        for i in range(2 * n - 1, n - 1, -1):
            total += nums[i] - heapq.heappushpop(largest, nums[i])
            best = min(best, prefix[i - n] - total)
        return best
