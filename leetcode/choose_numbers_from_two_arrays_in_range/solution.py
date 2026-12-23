class Solution:
    # Time: O(n * s) where s = sum(nums1) + sum(nums2)
    # Space: O(s)
    def count_subranges(self, nums1: list[int], nums2: list[int]) -> int:
        mod = 1_000_000_007
        total1, total2 = sum(nums1), sum(nums2)
        size = total1 + total2 + 1
        # ways[total2 + d]: choices for ranges ending at the previous index with difference d
        ways = [0] * size
        answer = 0
        for a, b in zip(nums1, nums2, strict=True):
            current = [0] * size
            current[total2 + a] += 1
            current[total2 - b] += 1
            for j, count in enumerate(ways):
                if count:
                    current[j + a] = (current[j + a] + count) % mod
                    current[j - b] = (current[j - b] + count) % mod
            ways = current
            answer = (answer + ways[total2]) % mod
        return answer
