class Solution:
    # Time: O(1)
    # Space: O(1)
    def number_of_days(self, year: int, month: int) -> int:
        if month == 2:
            is_leap = year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)
            return 29 if is_leap else 28
        return 30 if month in (4, 6, 9, 11) else 31
