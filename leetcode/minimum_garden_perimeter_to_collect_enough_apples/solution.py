class Solution:
    # Time: O(log n)
    # Space: O(1)
    def minimum_perimeter(self, needed_apples: int) -> int:
        # half side k holds 2k(k+1)(2k+1) >= 4k^3 apples, so high is always enough
        low, high = 1, 1 << (needed_apples.bit_length() // 3 + 1)
        while low < high:
            mid = (low + high) // 2
            if 2 * mid * (mid + 1) * (2 * mid + 1) >= needed_apples:
                high = mid
            else:
                low = mid + 1
        return 8 * low
