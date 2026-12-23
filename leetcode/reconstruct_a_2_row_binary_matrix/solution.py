class Solution:
    # Time: O(n)
    # Space: O(n)
    def reconstruct_matrix(self, upper: int, lower: int, colsum: list[int]) -> list[list[int]]:
        twos = colsum.count(2)
        if upper + lower != sum(colsum) or min(upper, lower) < twos:
            return []

        upper_ones = upper - twos
        top: list[int] = []
        bottom: list[int] = []
        for total in colsum:
            value = 1 if total == 2 else int(total == 1 and upper_ones > 0)
            if total == 1:
                upper_ones -= value
            top.append(value)
            bottom.append(total - value)
        return [top, bottom]
