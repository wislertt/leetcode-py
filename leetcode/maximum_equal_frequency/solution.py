from collections import defaultdict


class Solution:
    # Time: O(n)
    # Space: O(n)
    def max_equal_freq(self, nums: list[int]) -> int:
        count: defaultdict[int, int] = defaultdict(int)
        values_with_count: defaultdict[int, int] = defaultdict(int)
        max_count = 0
        longest = 0

        for length, num in enumerate(nums, start=1):
            values_with_count[count[num]] -= 1
            count[num] += 1
            values_with_count[count[num]] += 1
            max_count = max(max_count, count[num])

            all_distinct = max_count == 1
            # Every value but one has max_count, and the odd one appears once
            drop_single = max_count * values_with_count[max_count] == length - 1
            # One value has max_count, and every other has one less
            lower = max_count - 1
            trim_highest = (
                values_with_count[max_count] == 1
                and max_count + lower * values_with_count[lower] == length
            )
            if all_distinct or drop_single or trim_highest:
                longest = length

        return longest
