class Solution:
    # Time: O(1)
    # Space: O(1)
    def nth_person_gets_nth_seat(self, n: int) -> float:
        # The last passenger ends in seat 1 or seat n, each equally likely.
        return 1.0 if n == 1 else 0.5
