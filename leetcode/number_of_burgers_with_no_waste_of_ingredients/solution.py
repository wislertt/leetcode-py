class Solution:
    # Time: O(1)
    # Space: O(1)
    def num_of_burgers(self, tomato_slices: int, cheese_slices: int) -> list[int]:
        jumbo, remainder = divmod(tomato_slices - 2 * cheese_slices, 2)
        if remainder or not 0 <= jumbo <= cheese_slices:
            return []
        return [jumbo, cheese_slices - jumbo]
