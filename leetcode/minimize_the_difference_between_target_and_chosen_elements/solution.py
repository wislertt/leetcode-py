class Solution:
    # Bitset DP: bit s is set when sum s is reachable.
    # m rows, n columns, v the largest value, t the target, w the machine word size.
    # Time: O(m * n + m * min(n, v) * m * v / w + t / w)
    # Space: O((m * v + t) / w + min(n, v))
    def minimize_the_difference(self, mat: list[list[int]], target: int) -> int:
        reachable = 1
        for row in mat:
            shifted = 0
            for value in set(row):
                shifted |= reachable << value
            reachable = shifted

        best: list[int] = []
        below = reachable & ((1 << (target + 1)) - 1)
        if below:
            best.append(target - (below.bit_length() - 1))
        above = reachable >> target
        if above:
            best.append((above & -above).bit_length() - 1)
        return min(best)
