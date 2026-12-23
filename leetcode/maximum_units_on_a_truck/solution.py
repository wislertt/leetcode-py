class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def maximum_units(self, box_types: list[list[int]], truck_size: int) -> int:
        total = 0
        remaining = truck_size
        for count, units in sorted(box_types, key=lambda box: box[1], reverse=True):
            taken = min(count, remaining)
            total += taken * units
            remaining -= taken
            if remaining == 0:
                break
        return total
