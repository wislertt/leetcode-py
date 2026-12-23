class Solution:
    # Time: O(n + m), m = len(nums), n = total length of groups (KMP per group)
    # Space: O(k), k = length of the longest group (failure table)
    def can_choose(self, groups: list[list[int]], nums: list[int]) -> bool:
        pos = 0
        for group in groups:
            fail = [0] * len(group)
            matched = 0
            for i in range(1, len(group)):
                while matched and group[i] != group[matched]:
                    matched = fail[matched - 1]
                if group[i] == group[matched]:
                    matched += 1
                fail[i] = matched

            matched = 0
            while matched < len(group):
                if pos == len(nums):
                    return False
                while matched and nums[pos] != group[matched]:
                    matched = fail[matched - 1]
                if nums[pos] == group[matched]:
                    matched += 1
                pos += 1
        return True
