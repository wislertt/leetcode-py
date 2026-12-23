class Solution:
    # Time: O(n * min(num_carpets, n / carpet_len)), n = len(floor)
    # Space: O(n)
    def minimum_white_tiles(self, floor: str, num_carpets: int, carpet_len: int) -> int:
        n = len(floor)
        if num_carpets * carpet_len >= n:
            return 0

        # best[i]: fewest visible white tiles among the first i, with the carpets so far
        best = [0]
        for tile in floor:
            best.append(best[-1] + (tile == "1"))

        for _ in range(num_carpets):
            current = [0]
            for i, tile in enumerate(floor, start=1):
                skip = current[-1] + (tile == "1")
                cover = best[max(i - carpet_len, 0)]
                current.append(min(skip, cover))
            best = current

        return best[n]
