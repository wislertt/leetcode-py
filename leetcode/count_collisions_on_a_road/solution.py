class Solution:
    # Time: O(n)
    # Space: O(n)
    def count_collisions(self, directions: str) -> int:
        # Edge cars driving outward never collide; every other moving car must stop
        trapped = directions.lstrip("L").rstrip("R")
        return len(trapped) - trapped.count("S")
