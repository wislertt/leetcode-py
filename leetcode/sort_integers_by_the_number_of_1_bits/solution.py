class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def sort_by_bits(self, arr: list[int]) -> list[int]:
        return sorted(arr, key=lambda x: (x.bit_count(), x))
