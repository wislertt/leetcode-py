class Solution:
    # Time: O(1)
    # Space: O(1)
    def sum_of_three(self, num: int) -> list[int]:
        middle, remainder = divmod(num, 3)
        return [] if remainder else [middle - 1, middle, middle + 1]
