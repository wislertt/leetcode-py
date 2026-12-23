class Solution:
    # Time: O(n)
    # Space: O(n)
    def are_numbers_ascending(self, s: str) -> bool:
        previous = 0
        for token in s.split():
            if token.isdigit():
                value = int(token)
                if value <= previous:
                    return False
                previous = value
        return True
