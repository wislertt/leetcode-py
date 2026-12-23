import random


class Solution:
    # Time: O(m * n) expected (prefix XOR, then quickselect)
    # Space: O(m * n)
    def kth_largest_value(self, matrix: list[list[int]], k: int) -> int:
        column_xor = [0] * len(matrix[0])
        values: list[int] = []
        for row in matrix:
            running = 0
            for j, cell in enumerate(row):
                column_xor[j] ^= cell
                running ^= column_xor[j]
                values.append(running)

        while True:
            pivot = random.choice(values)
            larger = [value for value in values if value > pivot]
            if k <= len(larger):
                values = larger
                continue
            at_least = len(larger) + values.count(pivot)
            if k <= at_least:
                return pivot
            k -= at_least
            values = [value for value in values if value < pivot]
