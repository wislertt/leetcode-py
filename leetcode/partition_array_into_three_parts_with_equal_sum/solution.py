class Solution:
    # Time: O(n)
    # Space: O(1)
    def can_three_parts_equal_sum(self, arr: list[int]) -> bool:
        target, remainder = divmod(sum(arr), 3)
        if remainder:
            return False

        parts = 0
        running = 0
        for num in arr:
            running += num
            if running == target:
                parts += 1
                running = 0

        # A zero target can give more than three parts, and the extra ones merge into the last
        return parts >= 3
