class Solution:
    # Time: O(len(left) + len(right))
    # Space: O(1)
    def get_last_moment(self, n: int, left: list[int], right: list[int]) -> int:
        # Colliding ants swapping directions is the same as passing through each other.
        return max(max(left, default=0), n - min(right, default=n))
