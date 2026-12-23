class Solution:
    # Time: O(m) for m reserved seats
    # Space: O(m)
    def max_number_of_families(self, n: int, reserved_seats: list[list[int]]) -> int:
        rows: dict[int, int] = {}
        for row, seat in reserved_seats:
            rows[row] = rows.get(row, 0) | (1 << seat)

        left, middle, right = 0b0000111100, 0b0011110000, 0b1111000000
        total = 2 * (n - len(rows))
        for taken in rows.values():
            sides = (not taken & left) + (not taken & right)
            total += sides or int(not taken & middle)
        return total
