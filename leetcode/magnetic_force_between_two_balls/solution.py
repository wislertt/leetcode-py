class Solution:
    # Time: O(n log n + n log(d / m)), d = max(position) - min(position)
    # Space: O(n) for the sorted copy
    def max_distance(self, position: list[int], m: int) -> int:
        baskets = sorted(position)
        low, high = 1, (baskets[-1] - baskets[0]) // (m - 1)
        while low < high:
            gap = (low + high + 1) // 2
            placed, last = 1, baskets[0]
            for basket in baskets:
                if basket - last >= gap:
                    placed, last = placed + 1, basket
            if placed >= m:
                low = gap
            else:
                high = gap - 1
        return low
