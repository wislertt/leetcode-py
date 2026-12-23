class Solution:
    # Time: O(sqrt(n))
    # Space: O(1)
    def kth_factor(self, n: int, k: int) -> int:
        i = 1
        while i * i <= n:
            if n % i == 0:
                k -= 1
                if k == 0:
                    return i
            i += 1
        # Walk the paired factors n // i in ascending order, skipping a square root already counted
        i -= 1
        if i * i == n:
            i -= 1
        while i > 0:
            if n % i == 0:
                k -= 1
                if k == 0:
                    return n // i
            i -= 1
        return -1
