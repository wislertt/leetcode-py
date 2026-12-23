from datetime import date


class Solution:
    # Time: O(1), the dates have a fixed length
    # Space: O(1)
    def days_between_dates(self, date1: str, date2: str) -> int:
        return abs((date.fromisoformat(date2) - date.fromisoformat(date1)).days)
