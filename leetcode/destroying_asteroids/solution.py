class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def asteroids_destroyed(self, mass: int, asteroids: list[int]) -> bool:
        for asteroid in sorted(asteroids):
            if asteroid > mass:
                return False
            mass += asteroid
        return True
