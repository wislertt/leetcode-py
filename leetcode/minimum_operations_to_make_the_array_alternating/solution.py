from collections import Counter


class Solution:
    # Time: O(n)
    # Space: O(n)
    def minimum_operations(self, nums: list[int]) -> int:
        even_top = self._top_two(nums[::2])
        odd_top = self._top_two(nums[1::2])
        # Each side holds two different values, so one pair always differs
        return len(nums) - max(
            even_count + odd_count
            for even_value, even_count in even_top
            for odd_value, odd_count in odd_top
            if even_value != odd_value
        )

    def _top_two(self, values: list[int]) -> list[tuple[int, int]]:
        # 0 is not a valid element, so these fillers never add to a count
        return [*Counter(values).most_common(2), (0, 0), (-1, 0)][:2]
