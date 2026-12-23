class Solution:
    # Time: O(1)
    # Space: O(1)
    def square_is_white(self, coordinates: str) -> bool:
        file, rank = coordinates
        return (ord(file) + int(rank)) % 2 == 1
