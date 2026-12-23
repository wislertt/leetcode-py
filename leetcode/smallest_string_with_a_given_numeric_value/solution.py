class Solution:
    # Time: O(n)
    # Space: O(n)
    def get_smallest_string(self, n: int, k: int) -> str:
        # Fill from the back with 'z' as far as the surplus over all 'a' allows
        z_count, extra = divmod(k - n, 25)
        if z_count == n:
            return "z" * n
        middle = chr(ord("a") + extra)
        return "a" * (n - z_count - 1) + middle + "z" * z_count
