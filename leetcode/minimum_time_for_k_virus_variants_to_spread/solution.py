class Solution:
    # Time: O(n^2 * log(C)), C is the coordinate range: n log n sort, then log(C) checks of O(n^2)
    # Space: O(n)
    def min_days_k_variants(self, points: list[list[int]], k: int) -> int:
        # In (u, v) = (x + y, x - y) a diamond is a square, and grid cells have u, v of equal parity
        rotated = sorted(((x + y, x - y) for x, y in points), key=lambda p: p[1])

        def reachable(day: int) -> bool:
            for center, _ in rotated:
                for u in (center - day, center - day + 1):
                    vs = [v for other, v in rotated if abs(other - u) <= day]
                    for low, high in zip(vs, vs[k - 1 :], strict=False):
                        start, end = high - day, low + day
                        if start < end or (start == end and (start - u) % 2 == 0):
                            return True
            return False

        left, right = 0, max(u for u, _ in rotated) - min(u for u, _ in rotated)
        right += rotated[-1][1] - rotated[0][1]
        while left < right:
            mid = (left + right) // 2
            if reachable(mid):
                right = mid
            else:
                left = mid + 1
        return left
